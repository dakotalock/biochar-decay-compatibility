"""Exact three-moment compatibility checks for a normalized stationary decay mixture."""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import sqrt


def exact(x):
    if type(x) is int or isinstance(x,(Q,str)):
        return Q(x)
    raise TypeError("Use exact decimals as strings, integers, or Fraction")


def band(pair):
    a,b=map(exact,pair)
    if not 0<=a<=b<=1:
        raise ValueError("Stock bands must be ordered and inside [0,1]")
    return a,b


@dataclass(frozen=True)
class Prediction:
    lower_squared: Q
    upper: Q

    @property
    def lower_approx(self):
        return sqrt(float(self.lower_squared))


def predict(first, second):
    """Sharp third-stock interval. Return None if the first two bands disagree."""
    a,b=band(first)
    c,d=band(second)
    lo=max(a,c)
    # Feasible x values: lo <= x <= min(b,sqrt(d)).
    if lo>b or lo**2>d:
        return None
    if b*b<c:
        low2=(c*c/b)**2
    elif lo*lo>c:
        low2=lo**6
    else:
        low2=c**3
    x=max(lo,min(d,b))
    y=min(x,d)
    high=Q(1) if x==1 else y-(x-y)**2/(1-x)
    return Prediction(low2,high)


def audit(first,second,third):
    """Return a status and the sharp prediction from only the first two bands."""
    p=predict(first,second)
    e,f=band(third)
    if p is None:
        return "early_bands_incompatible",p
    if f*f<p.lower_squared:
        return "third_too_low",p
    if e>p.upper:
        return "third_too_high",p
    return "compatible",p


def uniform_slack(first, second, third, steps=48):
    """Return a rational bracket on minimum common additive band widening."""
    if type(steps) is not int or steps<0:
        raise ValueError("Number of bisection steps must be a nonnegative integer")
    boxes=tuple(map(band,(first,second,third)))
    def works(r):
        wider=[(max(0,a-r),min(1,b+r)) for a,b in boxes]
        return audit(*wider)[0]=='compatible'
    lo,hi=Q(0),Q(1)
    if works(lo):
        return lo,lo
    for _ in range(steps):
        r=(lo+hi)/2
        if works(r):
            hi=r
        else:
            lo=r
    return lo,hi


if __name__ == "__main__":
    a,b,c=("0.74","0.76"),("0.59","0.61"),("0.55","0.56")
    v,p=audit(a,b,c)
    print(f"Noisy synthetic example: {v}; sharp third stock prediction "
          f"{p.lower_approx:.4%} to {float(p.upper):.4%}")
    print(f"Third reading alone needs at least {float(Q(c[0])-p.upper):.4%} "
          "additional downward tolerance (fraction printed as percent).")
    l,h=uniform_slack(a,b,c)
    print(f"With all three bands widened: minimum common widening in "
          f"[{float(l):.8%}, {float(h):.8%}]")
