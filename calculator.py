import math

def trace(length_mm,width_mm,thickness_um,current_a):
    if not all(map(math.isfinite,(length_mm,width_mm,thickness_um,current_a))) or min(length_mm,width_mm,thickness_um)<=0 or current_a<0: raise ValueError('Invalid geometry or current')
    r=1.68e-8*(length_mm/1000)/((width_mm/1000)*(thickness_um/1e6))
    return {'resistance_ohm':r,'drop_v':current_a*r,'power_w':current_a**2*r}
if __name__ == '__main__': print(trace(100,1,35,1))
