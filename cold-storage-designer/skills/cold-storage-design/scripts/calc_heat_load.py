#!/usr/bin/env python3
"""
冷库耗冷量计算辅助脚本 (Cold Storage Heat Load Calculator)

基于 GB 50072-2021《冷库设计标准》
支持 Q1-Q5, Qq, Qj 逐项计算

用法:
    python calc_heat_load.py
    或导入模块在计算书中使用
"""

def calc_Q1(K, A, a, tw, tn):
    """
    围护结构耗冷量 Q1 (W)
    K  — 传热系数 (W/m2.K)
    A  — 传热面积 (m2)
    a  — 温差修正系数
    tw — 室外计算温度 (℃)
    tn — 室内设计温度 (℃)
    """
    return K * A * a * (tw - tn)


def calc_Q2a(G_prime, h1, h2, tau):
    """
    食品放热量 Q2a (W)
    G'   — 每日进货量 (kg/d)
    h1   — 食品入库时比焓 (kJ/kg)
    h2   — 食品出库时比焓 (kJ/kg)
    tau  — 冷却加工时间 (h), 冷藏间取 24h
    """
    return G_prime * (h1 - h2) / (3.6 * tau)


def calc_Q2b(G_prime, Bb, cb, t1, t2, tau):
    """
    包装材料放热量 Q2b (W)
    Bb — 包装材料质量系数 (kg/kg)
    cb — 包装材料比热 (kJ/kg.K)
    t1 — 包装材料入库温度 (℃)
    t2 — 包装材料出库温度 (℃)
    """
    return G_prime * Bb * cb * (t1 - t2) / (3.6 * tau)


def calc_Q2c(G_prime, q1, q2):
    """
    冷却呼吸热 Q2c (W) — 仅果蔬库
    q1 — 冷却初始温度呼吸热 (W/t)
    q2 — 冷却终止温度呼吸热 (W/t)
    """
    return G_prime * (q1 + q2) / 2


def calc_Q2d(G, G_prime, q2):
    """
    冷藏呼吸热 Q2d (W) — 仅果蔬库
    G  — 库房容量 (t)
    G' — 每日进货量 (t)
    """
    return (G - G_prime) * q2


def calc_Q2_冷藏(G_prime, h1, h2, tau):
    """冻结物冷藏 Q2 = Q2a (无呼吸热)"""
    return calc_Q2a(G_prime, h1, h2, tau)


def calc_Q3(Vn, n, rho_n, hw, hn):
    """
    通风换气耗冷量 Q3 (W)
    Vn    — 库房净容积 (m3)
    n     — 每日换气次数 (次/d), 果蔬库 2~3
    rho_n — 空气密度 (kg/m3)
    hw    — 室外空气焓 (kJ/kg)
    hn    — 室内空气焓 (kJ/kg)
    """
    return Vn * n * rho_n * (hw - hn) / (3.6 * 24)


def calc_Q4_照明(A, q_light):
    """
    照明耗冷 Q4a (W)
    A       — 库房面积 (m2)
    q_light — 照明功率密度 (W/m2), 2.3~4.7
    """
    return A * q_light


def calc_Q4_开门(Vn, n, rho_n, hw, hn):
    """开门耗冷 Q4b — 可用 Q3 同式估算"""
    return Vn * n * rho_n * (hw - hn) / (3.6 * 24)


def calc_Q4_人员(n_person, q_person=279):
    """
    操作人员耗冷 Q4c (W)
    n_person — 操作人员数
    q_person — 每人散热量 (W), tn >= -5℃ 取 279
    """
    return n_person * q_person


def calc_Q5(Pd, xi, b):
    """
    电动机运转耗冷 Q5 (W)
    Pd — 电机额定功率 (kW)
    xi — 安装系数: 冷间内 1.0, 冷间外 0.75
    b  — 负荷系数: 冷风机 1.0, 其他按实际
    """
    return 1000 * Pd * xi * b


def calc_Qq(Q1, Q2, Q3, Q4, Q5, P=1.0):
    """
    冷却设备负荷 Qq (W)
    P — 负荷系数, 一般取 1.0
    """
    return Q1 + P * Q2 + Q3 + Q4 + Q5


def calc_Qj(Q1, Q2, Q3, Q4, Q5, R=1.07,
            n1=1.0, n2=0.6, n3=1.0, n4=0.4, n5=0.4):
    """
    机械负荷 Qj (W)
    R     — 安全系数 1.07
    n1~n5 — 各耗冷量修正系数
    """
    return R * (n1*Q1 + n2*Q2 + n3*Q3 + n4*Q4 + n5*Q5)


def calc_K(alpha_w, materials, alpha_n):
    """
    围护结构传热系数 K (W/m2.K)
    alpha_w  — 外表面放热系数 (W/m2.K)
    materials — list of (thickness_m, lambda)
    alpha_n  — 内表面放热系数 (W/m2.K)
    """
    R = 1/alpha_w + sum(d/lam for d, lam in materials) + 1/alpha_n
    return 1/R


def calc_R_min(tg, td, t1, b, Rw):
    """
    最小热阻校核 R_min (m2.K/W)
    tg — 围护结构高温侧温度 (℃)
    td — 围护结构低温侧露点温度 (℃)
    t1 — 围护结构低温侧温度 (℃)
    b  — 围护结构热惰性指标修正系数
    Rw — 外表面换热阻 (m2.K/W)
    """
    return (tg - td) / (tg - t1) * b * Rw


# ---------- 典型食品焓值速查 (kJ/kg) ----------
FOOD_ENTHALPY = {
    # 苹果 (早熟)
    "apple_early": {
        "temp": {0: 320, 4: 330, 10: 348, 20: 370, 30: 390},
        "density": 230,  # kg/m3
    },
    # 冻猪肉
    "frozen_pork": {
        "temp": {-15: 20, -18: 15, -20: 12, -25: 5},
        "density": 400,  # kg/m3
    },
    # 鲜蛋
    "fresh_egg": {
        "temp": {0: 270, 5: 280, 10: 290},
        "density": 300,
    },
    # 冻鱼
    "frozen_fish": {
        "temp": {-15: 25, -18: 18, -20: 15, -25: 8},
        "density": 450,
    },
}


def get_food_enthalpy(food_key, temp):
    """取食品在给定温度的焓值 (kJ/kg)"""
    data = FOOD_ENTHALPY.get(food_key, {})
    temp_map = data.get("temp", {})
    # 若精确匹配则返回, 否则线性插值
    if temp in temp_map:
        return temp_map[temp]
    temps = sorted(temp_map.keys())
    if temp < temps[0]:
        return temp_map[temps[0]]
    if temp > temps[-1]:
        return temp_map[temps[-1]]
    for i in range(len(temps)-1):
        if temps[i] <= temp <= temps[i+1]:
            t0, t1 = temps[i], temps[i+1]
            v0, v1 = temp_map[t0], temp_map[t1]
            return v0 + (v1 - v0) * (temp - t0) / (t1 - t0)
    return temp_map[temps[-1]]


def calc_Vp(Qj, q0, v1, lam):
    """
    压缩机理论输气量 Vp (m3/h)
    q0 — 单位质量制冷量 (kJ/kg)
    v1 — 吸气状态比容 (m3/kg)
    lam — 输气系数
    """
    qv = q0 / v1  # 单位容积制冷量 (kJ/m3)
    Vp = Qj / (qv * lam) * 3.6  # m3/h
    return Vp, qv


def calc_condenser_area(Qk, qF):
    """
    冷凝器传热面积 (m2)
    Qk — 冷凝器热负荷 (W)
    qF — 单位面积热负荷 (W/m2)
    """
    return Qk / qF


def calc_air_cooler_area(Qq, K, dt):
    """
    冷风机/蒸发器传热面积 (m2)
    Qq — 冷却设备负荷 (W)
    K  — 传热系数 (W/m2.K)
    dt — 传热温差 (℃)
    """
    return Qq / (K * dt)


def calc_pipe_diameter(m_flow, rho, v):
    """
    管道内径计算 (m)
    m_flow — 质量流量 (kg/s)
    rho    — 流体密度 (kg/m3)
    v      — 流速 (m/s)
    """
    from math import sqrt, pi
    return sqrt(4 * m_flow / (rho * v * pi))


# ---------- 示例: 西安 500t 苹果冷藏库 Q1 计算 ----------
def example_xian_500t():
    """展示单间冷藏间 Q1 计算过程"""
    print("=" * 60)
    print("示例：西安市500t苹果冷藏库 - 单间 Q1 计算")
    print("=" * 60)

    # 外墙
    K_wall = calc_K(23, [(0.37, 0.814), (0.003, 0.17), (0.3, 0.105)], 18)
    print(f"\n外墙 K = {K_wall:.3f} W/m2.K")
    A_wall = 9.5 * 6 * 2 + 10 * 6 * 2  # m2
    Q1_wall = calc_Q1(K_wall, A_wall, 1.0, 30.8, 0)
    print(f"外墙 Q1 = {Q1_wall:.1f} W")

    # 屋顶
    K_roof = calc_K(23, [(0.1, 1.547), (0.2, 0.105), (0.003, 0.17),
                          (0.1, 1.547), (0.15, 0.04), (0.003, 0.17), (0.02, 0.93)], 18)
    print(f"屋顶 K = {K_roof:.3f} W/m2.K")
    A_roof = 9.5 * 10  # m2
    Q1_roof = calc_Q1(K_roof, A_roof, 1.0, 30.8, 0)
    print(f"屋顶 Q1 = {Q1_roof:.1f} W")

    print(f"\n单间 Q1 小计 = {Q1_wall + Q1_roof:.1f} W")
    print(f"8间 Q1 合计 = {(Q1_wall + Q1_roof) * 8:.1f} W")


if __name__ == "__main__":
    example_xian_500t()