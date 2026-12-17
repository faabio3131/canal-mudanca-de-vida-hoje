import unittest
from controle_av import check, captions

class Triagem(unittest.TestCase):
    def setUp(self):
        self.v=dict(codec_type="video",width=1920,height=1080,codec_name="h264",
                    avg_frame_rate="25/1",r_frame_rate="25/1",duration="10")
        self.a=dict(codec_type="audio",codec_name="aac",channels=2,sample_rate="48000",duration="10")
        self.vol=dict(input_i="-16",input_tp="-1.1")
    def result(self):
        return check(dict(streams=[self.v,self.a]),self.vol,(1920,1080))
    def test_ok_repeat(self):
        self.assertEqual(self.result(),[])
        self.assertEqual(self.result(),[])
    def test_preview(self):
        self.v.update(width=1280,height=720,avg_frame_rate="12/1")
        self.a.update(channels=1,duration="9")
        self.assertEqual(len(self.result()),4)
    def test_loudness(self):
        self.vol.update(input_i="-inf",input_tp="0")
        self.assertEqual(len(self.result()),2)
    def test_subtitles(self):
        cue="1\n00:00:00,000 --> 00:00:02,000\nTeste"
        self.assertEqual(captions(cue,2),[])
        for s in ("",cue+"\n\n2\n00:00:01,000 --> 00:00:03,000\nOi",cue.replace("02,000","10,000")):
            self.assertTrue(captions(s,3))

if __name__=="__main__":
    unittest.main()
