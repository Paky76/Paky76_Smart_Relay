import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"gateway"))
from logic import validate_command, parse_voice, decode_state

class TestLogic(unittest.TestCase):
    def test_channels(self):
        for ch in range(5):
            for on in (True,False):
                self.assertEqual(validate_command(ch,on),f"{ch}:{int(on)}")
    def test_invalid(self):
        for a,b in [(5,True),(-1,True),(True,True),(1,1),("1",True),(0,None)]:
            with self.assertRaises(ValueError): validate_command(a,b)
    def test_voice(self):
        cases={"JARVIS, accendi la luce del soggiorno.":(1,True),
               "spegni la luce della camera":(2,False),
               "attiva la ventilazione":(3,True),
               "disattiva il dispositivo aux":(4,False),
               "spegni tutto":(0,False)}
        for text,expected in cases.items(): self.assertEqual(parse_voice(text),expected)
    def test_reject_voice(self):
        for text in ["non accendere la luce del soggiorno","forse spegni tutto",
                     "accendi la luce del soggiorno e il resto","ciao",None]:
            with self.assertRaises(ValueError): parse_voice(text)
    def test_state(self):
        self.assertEqual(decode_state(b'{"session":"0123456789abcdef","mask":15}'),("0123456789abcdef",15))
        for payload in [b'{}',b'{"session":"bad","mask":0}',b'{"session":"0123456789abcdef","mask":16}',b'[]']:
            with self.assertRaises(ValueError): decode_state(payload)
if __name__=="__main__": unittest.main()
