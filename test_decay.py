import random
import unittest
from fractions import Fraction as Q
from decay import predict,audit,uniform_slack


class DecayTests(unittest.TestCase):
    def test_monotonic_and_log_convex_not_enough(self):
        x,y,z=map(Q,('0.75','0.60','0.55'))
        self.assertTrue(x>=y>=z and x*x<=y and y*y<=x*z)
        v,p=audit((x,x),(y,y),(z,z))
        self.assertEqual((v,p.lower_squared,p.upper),("third_too_high",Q('0.48')**2,Q('0.51')))

    def test_noisy_too_high_and_touch(self):
        a,b=("0.74","0.76"),("0.59","0.61")
        v,p=audit(a,b,("0.55","0.56"))
        self.assertEqual((v,p.upper),("third_too_high",Q('0.545')))
        self.assertEqual(audit(a,b,("0.545","0.56"))[0],"compatible")

    def test_irrational_lower_compared_exactly(self):
        p=predict(("0.6","0.8"),("0.5","0.6"))
        self.assertEqual(p.lower_squared,Q(1,8))
        self.assertEqual(audit(("0.6","0.8"),("0.5","0.6"),("0.35","0.3535"))[0],"third_too_low")
        self.assertEqual(audit(("0.6","0.8"),("0.5","0.6"),("0.35","0.3536"))[0],"compatible")

    def test_early_conflict_boundaries_and_invalid(self):
        self.assertEqual(audit(("0.8","0.9"),("0.4","0.6"),("0.4","0.7"))[0],"early_bands_incompatible")
        for x in (0,1):
            self.assertEqual(audit((x,x),(x,x),(x,x))[0],"compatible")
        with self.assertRaises(ValueError):
            predict(("0.9","0.1"),(0,1))

    def test_common_slack_boundary(self):
        h=(("0.74","0.76"),("0.59","0.61"),("0.55","0.56"))
        lo,hi=uniform_slack(*h)
        self.assertEqual(hi-lo,Q(1,2**48))
        for r,expected in ((lo,False),(hi,True)):
            w=[(max(0,Q(a)-r),min(1,Q(b)+r)) for a,b in h]
            self.assertEqual(audit(*w)[0]=="compatible",expected)
        self.assertEqual(uniform_slack((0,1),(0,1),(0,1)),(0,0))

    def test_generated_pools_and_fixed_moment_sharp_witnesses(self):
        rng=random.Random(49)
        for _ in range(500):
            v=[Q(rng.randrange(21),20) for _ in range(4)]
            raw=[rng.randrange(1,10) for _ in v]
            w=[Q(k,sum(raw)) for k in raw]
            x,y,z=(sum(h*t**j for h,t in zip(w,v)) for j in (1,2,3))
            self.assertEqual(audit((x,x),(y,y),(z,z))[0],"compatible")
            p=predict((x,x),(y,y))
            if 0<x<1:
                low_v=y/x; low_w=x*x/y
                high_v=(x-y)/(1-x); high_w=(1-x)/(1-high_v)
                for k,truth in ((1,x),(2,y)):
                    self.assertEqual(low_w*low_v**k,truth)
                    self.assertEqual(high_w*high_v**k+1-high_w,truth)
                self.assertEqual((low_w*low_v**3)**2,p.lower_squared)
                self.assertEqual(high_w*high_v**3+1-high_w,p.upper)

if __name__=="__main__":
    unittest.main()
