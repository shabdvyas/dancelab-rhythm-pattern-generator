"""Rhythm Pattern Generator - Euclidean rhythms for dance grooves."""

def euclidean(hits, steps):
    """Distribute hits as evenly as possible (Bjorklund-style via Bresenham)."""
    pattern=[0]*steps; bucket=0
    for i in range(steps):
        bucket+=hits
        if bucket>=steps:
            bucket-=steps; pattern[i]=1
    # rotate so first hit lands on step 0
    if 1 in pattern:
        k=pattern.index(1); pattern=pattern[k:]+pattern[:k]
    return pattern

def rotate(pattern, n):
    n%=len(pattern); return pattern[n:]+pattern[:n]

def render(name, pattern):
    cells="".join("X" if v else "." for v in pattern)
    grouped=" ".join(cells[i:i+4] for i in range(0,len(cells),4))
    return f"{name:<8} | {grouped} |"

def syncopation(pattern):
    """Share of hits on off-beats (odd 16th positions)."""
    hits=[i for i,v in enumerate(pattern) if v]
    if not hits: return 0.0
    return round(sum(1 for i in hits if i%2==1)/len(hits)*100,1)

def demo():
    print("=== Rhythm Pattern Generator (16 steps = 1 bar) ===")
    layers={"Kick":euclidean(4,16),"Clap":rotate(euclidean(2,16),4),
            "Shaker":euclidean(11,16),"Clave":euclidean(5,16)}
    for name,pat in layers.items():
        print(render(name,pat)+f"  hits={sum(pat)} syncopation={syncopation(pat)}%")
    print("\nClassic patterns:")
    for label,h,s in [("Tresillo 3/8",3,8),("Cinquillo 5/8",5,8),("Bossa nova 5/16",5,16),("Four-on-floor 4/16",4,16)]:
        print(render(label,euclidean(h,s)))
    print("\nCombined groove density per beat:")
    for beat in range(4):
        density=sum(sum(p[beat*4:(beat+1)*4]) for p in layers.values())
        print(f"  beat {beat+1}: {density} hits {'#'*density}")

if __name__=="__main__":
    demo()
