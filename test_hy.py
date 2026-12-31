import small_hy as h
from pathlib import Path
import wave,unittest

class TestHy(unittest.TestCase):
 def test_demo(self):
  folder=Path(__file__).parent/'examples'
  with wave.open(str(folder/'demo-hy.wav')) as f:
   self.assertEqual((f.getframerate(),f.getnchannels(),f.getsampwidth()),(16000,1,2))
   self.assertEqual(f.getnframes()*2,len(h.speak((folder/'demo.txt').read_text(encoding='utf-8'))))
 def test_question(self):
  c,s,q=next(h.parse('Ինչպե՞ս ես։'))
  self.assertEqual((c,q),(' inWpes es ','?'))
  self.assertEqual(c,next(h.parse('Ինչպես ես։'))[0])
 def test_input(self):
  for c,s,q in h.parse('ԱԲԳԴԵԶԷԸԹԺԻԼԽԾԿՀՁՂՃՄՅՆՇՈՉՊՋՌՍՎՏՐՑՈՒՓՔՕՖև 0123456789'):
   self.assertEqual(len(c),len(s));self.assertTrue(set(c)<=set(h.P))
  self.assertRaises(ValueError,h.speak,'...')
 def test_speed(self):
  self.assertLess(len(h.speak('Բարև',1.5)),len(h.speak('Բարև',.8)))
if __name__=='__main__':unittest.main()
