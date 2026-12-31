#include <WiFi.h>
#include <PubSubClient.h>
#include <esp_system.h>
#include "config.h"

// GPIO HIGH drives an external open-collector stage, which pulls IN low.
// Never connect the 5 V relay input directly to these GPIOs.
// Hardware revisions are not interchangeable. GPIO numbers, not Dx labels.
#if defined(CONFIG_IDF_TARGET_ESP32S3)
constexpr uint8_t PINS[] = {1, 2, 4, 5}; // XIAO ESP32-S3 Plus Rev 1.3: D0,D1,D3,D4
#elif defined(CONFIG_IDF_TARGET_ESP32C3)
constexpr uint8_t PINS[] = {3, 4, 5, 7}; // SuperMini Rev 1.1/1.2
#else
#error "Unsupported target: select XIAO_ESP32S3 or ESP32C3 Dev Module"
#endif
WiFiClient tcp;
PubSubClient mqtt(tcp);
String base = String("paky76/") + NODE_ID;
String session, cmdTopic;
uint8_t mask = 0;
uint32_t lastAttempt = 0, lastState = 0;
bool online = false;

void apply(uint8_t next) {
  mask = next & 15;
  for (int i = 0; i < 4; ++i) digitalWrite(PINS[i], (mask & (1 << i)) ? HIGH : LOW);
}
void publishState() {
  char payload[100];
  snprintf(payload, sizeof(payload), "{\"session\":\"%s\",\"mask\":%u}", session.c_str(), (unsigned)mask);
  if (!mqtt.publish((base + "/state").c_str(), payload, true)) {
    apply(0);
    tcp.stop();
    online = false;
  }
  lastState = millis();
}
void receive(char* topic, byte* payload, unsigned int len) {
  if (!online || String(topic) != cmdTopic || len != 3) return;
  // Accept exactly "0:0" (all off) through "4:1". 0:1 = all on.
  if (payload[0] < '0' || payload[0] > '4' || payload[1] != ':' ||
      (payload[2] != '0' && payload[2] != '1')) return;
  int ch = payload[0] - '0';
  bool on = payload[2] == '1';
  uint8_t bit = ch ? (1 << (ch - 1)) : 15;
  apply(on ? (mask | bit) : (mask & ~bit));
  publishState();
}
bool connectMqtt() {
  apply(0);
  uint32_t a = esp_random(), b = esp_random();
  char nonce[17];
  snprintf(nonce, sizeof(nonce), "%08lx%08lx", (unsigned long)a, (unsigned long)b);
  session = nonce;
  cmdTopic = base + "/cmd/" + session;
  String clientId = "paky-" + String(NODE_ID);
  if (!mqtt.connect(clientId.c_str(), MQTT_USER, MQTT_PASSWORD,
                    (base + "/availability").c_str(), 1, true, "offline")) return false;
  if (!mqtt.subscribe(cmdTopic.c_str(), 1) ||
      !mqtt.publish((base + "/availability").c_str(), "online", true)) {
    tcp.stop(); return false;
  }
  online = true;
  publishState();
  return online;
}
void setup() {
  for (uint8_t pin : PINS) { digitalWrite(pin, LOW); pinMode(pin, OUTPUT); }
  apply(0);
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.setAutoReconnect(true);
  WiFi.begin(WIFI_SSID, WIFI_PASSWORD);
  mqtt.setServer(MQTT_HOST, MQTT_PORT);
  mqtt.setCallback(receive);
  mqtt.setSocketTimeout(2);
  mqtt.setKeepAlive(10);
  mqtt.setBufferSize(512);
  lastAttempt = millis() - 3000;
}
void loop() {
  if (WiFi.status() != WL_CONNECTED || !mqtt.connected()) {
    apply(0);
    online = false;
    if (WiFi.status() == WL_CONNECTED && millis() - lastAttempt >= 3000) {
      lastAttempt = millis();
      connectMqtt();
    }
  } else {
    if (!mqtt.loop()) { apply(0); online = false; tcp.stop(); }
    else if (online && millis() - lastState >= 4000) publishState();
  }
  delay(10);
}
