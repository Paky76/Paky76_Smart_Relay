// PAKY76 Smart Relay Rev 1.2 – enclosure, units mm.
// ONLY SELV 5 V DC / low voltage loads. Not for mains.
// Set part in OpenSCAD: controller_base, controller_lid, relay_base,
// relay_lid, bridge, fit_controller, fit_relay or assembly.
part = "assembly";
$fn=48;
// Outer sizes: all printable main body pieces fit within 90 x 86 mm.
controller_w=86; relay_w=78; depth=90;
wall=2.4; floor_t=3.2; body_h=35; lid_t=2.8;
radius=4.5; lid_gap=0.35; lip_t=1.6; lip_h=2.2;
lid_boss_x=6.4; lid_boss_y=6.4; lid_boss_r=4.5;
lid_pilot_d=2.65; lid_screw_clear=3.45;
// Exact carrier dimensions from KiCad Rev 1.1.
pcb_w=66.04; pcb_d=50.80; pcb_hole_inset=3.81; pcb_standoff_h=5.0;
// Nominal 4-channel module only: measure your CW-022 variant first.
// Board long axis is Y, terminal block faces the outer right wall.
relay_pcb_w=55; relay_pcb_d=75;
relay_hole_x=3.5; relay_hole_y=3.5; relay_slot_length=10;
relay_hole_clear=3.5;
relay_standoff_h=6;
// Join two cases with two external underfloor plates and 4 M3 bolts.
// If separate, route a longer 6-wire cable and omit plates.
join_inset=5; join_y1=16; join_y2=74;
cable_y=44; cable_w=23; cable_z=17;
power_x=26; power_w=24; power_z=17;
load_y=45; load_w=69; load_z=15;
eps=0.04;

assert(controller_w>=pcb_w+2*wall+3);
assert(depth>=pcb_d+2*wall+3);
assert(relay_w>=relay_pcb_w+2*wall+4);
assert(depth>=relay_pcb_d+2*wall+3);

module rr2(w,d,r) {
  translate([r,r]) hull() for(x=[0,w-2*r]) for(y=[0,d-2*r])
    translate([x,y]) circle(r=r);
}
module rounded_box(w,d,h,r) { linear_extrude(h) rr2(w,d,r); }
module vertical_hole(x,y,d,z=-eps,h=100) {
  translate([x,y,z]) cylinder(d=d,h=h);
}
module slot_y(x,y,l,d,z,h) {
  translate([x,y,z]) linear_extrude(h) hull()
    for(dy=[-(l-d)/2,(l-d)/2]) translate([0,dy]) circle(d=d);
}
module slot_x(x,y,l,d,z,h) {
  translate([x,y,z]) rotate([0,0,90]) slot_y(0,0,l,d,0,h);
}
function bx(w)=[lid_boss_x,w-lid_boss_x];
function by()=[lid_boss_y,depth-lid_boss_y];
function carrier_x()=(controller_w-pcb_w)/2;
function carrier_y()=(depth-pcb_d)/2;
function relay_x()=(relay_w-relay_pcb_w)/2;
function relay_y()=(depth-relay_pcb_d)/2;
function carrier_holes()=[
  for(x=[pcb_hole_inset,pcb_w-pcb_hole_inset])
    for(y=[pcb_hole_inset,pcb_d-pcb_hole_inset]) [carrier_x()+x,carrier_y()+y]];
function relay_holes()=[
  for(x=[relay_hole_x,relay_pcb_w-relay_hole_x])
    for(y=[relay_hole_y,relay_pcb_d-relay_hole_y]) [relay_x()+x,relay_y()+y, y<relay_pcb_d/2?1:-1]];

// Enclosed walls are not intended to provide electrical fire or mains protection.
// Cable openings are U-notches, avoiding unsupported bridges in printed bases.
module side_cut(w,kind) {
  if(kind=="controller"){
    translate([w-wall-0.8,cable_y-cable_w/2,cable_z])
      cube([wall+2,cable_w,body_h+lid_t-cable_z+2]);
    // top-open notch at front for 5 V supply/USB service cable.
    translate([power_x-power_w/2,-1,power_z])
      cube([power_w,wall+2,body_h+lid_t-power_z+2]);
  }else{
    translate([-1,cable_y-cable_w/2,cable_z])
      cube([wall+2,cable_w,body_h+lid_t-cable_z+2]);
    translate([w-wall-.8,load_y-load_w/2,load_z])
      cube([wall+2,load_w,body_h+lid_t-load_z+2]);
  }
}
module lip_cut(w,kind) {
  // Relieve the protruding lip at each notch, not the top plate.
  if(kind=="controller"){
    translate([w-wall-lip_t-2,cable_y-cable_w/2-.5,body_h-lip_h-eps])
      cube([wall+lip_t+3,cable_w+1,lip_h+2*eps]);
    translate([power_x-power_w/2-.5,-1,body_h-lip_h-eps])
      cube([power_w+1,wall+lip_t+2,lip_h+2*eps]);
  }else{
    translate([-1,cable_y-cable_w/2-.5,body_h-lip_h-eps])
      cube([wall+lip_t+2,cable_w+1,lip_h+2*eps]);
    translate([w-wall-lip_t-2,load_y-load_w/2-.5,body_h-lip_h-eps])
      cube([wall+lip_t+3,load_w+1,lip_h+2*eps]);
  }
}
module base(w,kind) {
  difference(){
    union(){
      // hollow shell
      difference(){
        rounded_box(w,depth,body_h,radius);
        translate([wall,wall,floor_t]) rounded_box(w-2*wall,depth-2*wall,body_h+eps,max(0.8,radius-wall));
      }
      // corner cover screw pilots, joined into adjacent walls
      for(x=bx(w)) for(y=by())
        translate([x,y,floor_t-eps]) cylinder(r=lid_boss_r,h=body_h-floor_t+eps);
      // carrier integral mounting bosses. Relay uses purchased nylon standoffs.
      if(kind=="controller")
        for(h=carrier_holes()) translate([h[0],h[1],floor_t-eps])
          cylinder(d=8,h=pcb_standoff_h+eps);
    }
    // top blind holes, cover screws: use M3 plastic tapping screws ~8 mm.
    for(x=bx(w)) for(y=by())
      vertical_hole(x,y,lid_pilot_d,body_h-9,9+eps);
    if(kind=="controller"){
      for(h=carrier_holes()){
        // M3 nylon bolt inserted from bottom; counterbore for head.
        vertical_hole(h[0],h[1],3.4,-eps,floor_t+pcb_standoff_h+2*eps);
        vertical_hole(h[0],h[1],6.35,-eps,1.5+eps);
      }
    }else{
      // Four lengthwise slots, shift hole inward to make room for short/long boards.
      for(h=relay_holes()){
        slot_y(h[0],h[1]+h[2]*2,relay_slot_length,relay_hole_clear,-eps,floor_t+2*eps);
        slot_y(h[0],h[1]+h[2]*2,relay_slot_length+2.6,6.1,-eps,1.5+eps);
      }
    }
    // Underfloor bridge attachment holes, not through PCB.
    for(y=[join_y1,join_y2])
      vertical_hole(kind=="controller"?w-join_inset:join_inset,y,3.4,-eps,floor_t+2*eps);
    side_cut(w,kind);
  }
}
module top_label(w,kind) {
  // Engraved artwork, text faces outside when lid is in assembled coordinates.
  translate([w/2,12.7,body_h+lid_t-.65]) linear_extrude(.7+eps)
    text(kind=="controller"?"PAKY76":"SMART RELAY",size=kind=="controller"?8.1:5.8,font="DejaVu Sans:style=Bold",halign="center",valign="center");
  translate([w/2,23.1,body_h+lid_t-.65]) linear_extrude(.7+eps)
    text(kind=="controller"?"JARVIS / CONTROL":"4 CHANNELS",size=3.1,font="DejaVu Sans:style=Bold",halign="center",valign="center");
  translate([w/2,77,body_h+lid_t-.65]) linear_extrude(.7+eps)
    text("5 V DC ONLY",size=3.6,font="DejaVu Sans:style=Bold",halign="center",valign="center");
}
module lid(w,kind) {
  difference(){
    union(){
      translate([0,0,body_h]) rounded_box(w,depth,lid_t,radius);
      difference(){
        translate([wall+lid_gap,wall+lid_gap,body_h-lip_h])
          rounded_box(w-2*(wall+lid_gap),depth-2*(wall+lid_gap),lip_h+eps,max(.8,radius-wall-lid_gap));
        translate([wall+lid_gap+lip_t,wall+lid_gap+lip_t,body_h-lip_h-eps])
          rounded_box(w-2*(wall+lid_gap+lip_t),depth-2*(wall+lid_gap+lip_t),lip_h+3*eps,max(.5,radius-wall-lid_gap-lip_t));
        // ensure lip clears the tops of the four corner pillars
        for(x=bx(w)) for(y=by()) vertical_hole(x,y,2*lid_boss_r+.6,body_h-lip_h-eps,lip_h+3*eps);
        lip_cut(w,kind);
      }
    }
    for(x=bx(w)) for(y=by()) vertical_hole(x,y,lid_screw_clear,body_h-lip_h-eps,lid_t+lip_h+2*eps);
    // 2 staggered groups of slots for passive ventilation; decorative industrial grille.
    for(y=[34:5.3:65])
      for(x=[w/2-15,w/2+15])
        slot_x(x,y,25,2.4,body_h-eps,lid_t+2*eps);
    top_label(w,kind);
  }
}
// Lid outer face on print bed, lip upward.
module printable_lid(w,kind){
  translate([0,depth,body_h+lid_t]) rotate([180,0,0]) lid(w,kind);
}
// Join bridge as separate printable part. Two copies needed.
module bridge(){
  difference(){
    rounded_box(20,14,2.8,2.5);
    for(x=[5,15]) vertical_hole(x,7,3.4,-eps,2.8+2*eps);
  }
}
// fit gauges printed flat, thin, before spending material on enclosure.
module fit_controller(){
  difference(){
    rounded_box(pcb_w,pcb_d,1.2,1.0);
    for(x=[pcb_hole_inset,pcb_w-pcb_hole_inset]) for(y=[pcb_hole_inset,pcb_d-pcb_hole_inset])
      vertical_hole(x,y,3.2,-eps,1.2+2*eps);
    translate([4,12,-eps]) cube([pcb_w-8,pcb_d-24,1.2+2*eps]);
  }
}
module fit_relay(){
  difference(){
    rounded_box(relay_pcb_w,relay_pcb_d,1.2,1.0);
    for(h=relay_holes())
      slot_y(h[0]-relay_x(),h[1]-relay_y()+h[2]*2,relay_slot_length,relay_hole_clear,-eps,1.2+2*eps);
    translate([8,14,-eps]) cube([relay_pcb_w-16,relay_pcb_d-28,1.2+2*eps]);
  }
}
if(part=="controller_base") base(controller_w,"controller");
else if(part=="controller_lid") printable_lid(controller_w,"controller");
else if(part=="relay_base") base(relay_w,"relay");
else if(part=="relay_lid") printable_lid(relay_w,"relay");
else if(part=="bridge") bridge();
else if(part=="fit_controller") fit_controller();
else if(part=="fit_relay") fit_relay();
else if(part=="verify_controller"){
  intersection(){base(controller_w,"controller");translate([0,0,.01]) lid(controller_w,"controller");}
}
else if(part=="verify_relay"){
  intersection(){base(relay_w,"relay");translate([0,0,.01]) lid(relay_w,"relay");}
}
else if(part=="verify_pcb_controller"){
  intersection(){base(controller_w,"controller");
    translate([carrier_x(),carrier_y(),floor_t+pcb_standoff_h+.01]) cube([pcb_w,pcb_d,1.6]);}
}
else if(part=="verify_pcb_relay"){
  intersection(){base(relay_w,"relay");
    translate([relay_x(),relay_y(),floor_t+relay_standoff_h+.01]) cube([relay_pcb_w,relay_pcb_d,1.6]);}
}
else if(part=="assembly"){
  color("#24364b") base(controller_w,"controller");
  color("#d6dde4") lid(controller_w,"controller");
  translate([controller_w,0,0]) {
    color("#24364b") base(relay_w,"relay");
    color("#d6dde4") lid(relay_w,"relay");
  }
  for(y=[join_y1,join_y2]) translate([controller_w-10,y-7,-2.8]) color("#526273") bridge();
}
