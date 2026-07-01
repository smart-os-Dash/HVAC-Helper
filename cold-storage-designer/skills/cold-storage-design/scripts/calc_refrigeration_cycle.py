#!/usr/bin/env python3

import math

R717_SATURATED = {
    -30: (119.5, 148.0, 1423.0, 0.983),
    -28: (131.4, 152.0, 1428.0, 0.899),
    -25: (151.6, 158.0, 1436.0, 0.785),
    -20: (190.2, 167.0, 1441.0, 0.634),
    -15: (236.3, 175.0, 1443.0, 0.514),
    -10: (291.0, 171.9, 1443.7, 0.418),
    -5: (355.0, 190.0, 1446.0, 0.345),
    0: (429.4, 214.8, 1447.3, 0.290),
    5: (516.0, 235.0, 1448.0, 0.244),
    10: (615.0, 255.0, 1449.0, 0.206),
    15: (728.0, 270.0, 1450.0, 0.176),
    20: (857.0, 280.0, 1451.0, 0.149),
    25: (1003.0, 295.0, 1452.0, 0.128),
    30: (1167.0, 308.0, 1453.0, 0.110),
    35: (1350.0, 320.0, 1454.0, 0.095),
    36: (1386.0, 325.0, 1456.0, 0.092),
    38: (1465.0, 335.0, 1458.0, 0.087),
    40: (1555.0, 359.5, 1482.4, 0.083),
    41: (1590.0, 365.0, 1484.0, 0.081),
    42: (1635.0, 370.0, 1486.0, 0.079),
    45: (1780.0, 390.0, 1490.0, 0.073),
}

def interpolate_sat(temp):
    temps = sorted(R717_SATURATED.keys())
    if temp in R717_SATURATED:
        return R717_SATURATED[temp]
    if temp < temps[0]:
        return R717_SATURATED[temps[0]]
    if temp > temps[-1]:
        return R717_SATURATED[temps[-1]]
    for i in range(len(temps)-1):
        if temps[i] <= temp <= temps[i+1]:
            t0, t1 = temps[i], temps[i+1]
            v0, v1 = R717_SATURATED[t0], R717_SATURATED[t1]
            ratio = (temp - t0) / (t1 - t0)
            p = v0[0] + ratio * (v1[0] - v0[0])
            hf = v0[1] + ratio * (v1[1] - v0[1])
            hg = v0[2] + ratio * (v1[2] - v0[2])
            v = v0[3] + ratio * (v1[3] - v0[3])
            return (p, hf, hg, v)
    return R717_SATURATED[temps[-1]]

def calc_evaporator_temp(tn, dt=10):
    return tn - dt

def calc_condenser_temp_from_water(ts, dt1=3.5, dt2=6):
    t1 = ts + dt1
    t2 = t1 + dt2
    tk = t2 + 5
    return t1, t2, tk

def calc_pressure_ratio(pc, pe):
    pr = pc / pe
    stage = "单级压缩" if pr <= 8 else "双级压缩"
    return pr, stage

def calc_single_stage_cycle(Te, Tc, T_subcool):
    p1, hf1, hg1, v1 = interpolate_sat(Te)
    p3, hf3, hg3, v3 = interpolate_sat(Tc)
    h3 = interpolate_sat(T_subcool)[1]
    h4 = h3
    h2 = hg1 + 30
    q0 = hg1 - h4
    w = h2 - hg1
    qk = h2 - h3
    cop = q0 / w if w > 0 else 0
    qv = q0 / v1 if v1 > 0 else 0
    return {"p_evap":p1,"p_cond":p3,"h1":hg1,"h2":h2,"h3":h3,"h4":h4,"v1":v1,"q0":q0,"w":w,"qk":qk,"cop":cop,"qv":qv}

def calc_compressor_Vp(Qj, qv, lam=0.74):
    return Qj / (qv * lam) * 3.6

def example_xian_cycle():
    print("=" * 60)
    print("示例：西安市500t苹果冷藏库 - 热力循环计算")
    print("=" * 60)
    tn = 0
    ts = 27.9
    Te = calc_evaporator_temp(tn, dt=10)
    print(f"\n1. 蒸发温度 Te = {Te}C (冷风机dt=10C)")
    t1, t2, Tk = calc_condenser_temp_from_water(ts)
    print(f"2. 冷却水: 进水{t1:.1f}C, 出水{t2:.1f}C")
    print(f"   冷凝温度 Tk = {Tk:.1f}C")
    T_sc = Tk - 5
    print(f"3. 过冷温度 = {T_sc:.1f}C (过冷度5C)")
    cycle = calc_single_stage_cycle(Te, Tk, T_sc)
    print(f"\n4. 状态参数:")
    print(f"   蒸发压力 pe = {cycle["p_evap"]:.1f} kPa")
    print(f"   冷凝压力 pc = {cycle["p_cond"]:.1f} kPa")
    pr, stage = calc_pressure_ratio(cycle["p_cond"], cycle["p_evap"])
    print(f"   压力比 = {pr:.1f} -> {stage}")
    print(f"\n5. 单位制冷量 q0 = {cycle["q0"]:.1f} kJ/kg")
    print(f"   COP = {cycle["cop"]:.3f}")
    print(f"   单位容积制冷量 qv = {cycle["qv"]:.1f} kJ/m3")
    Qj = 86821
    lam = 0.74
    Vp = calc_compressor_Vp(Qj, cycle["qv"], lam)
    print(f"\n6. 压缩机所需理论输气量: Vp = {Vp:.1f} m3/h")
    print(f"   推荐: 2AV-12.5(141m3/h)x2台 = 282m3/h")

if __name__ == "__main__":
    example_xian_cycle()
