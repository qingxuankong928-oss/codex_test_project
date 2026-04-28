from __future__ import annotations

from typing import Optional


def prompt_positive_number(label: str) -> Optional[float]:
    while True:
        raw_value = input(f"请输入{label}，或输入 q 退出: ").strip()
        if raw_value.lower() == "q":
            return None

        try:
            value = float(raw_value)
        except ValueError:
            print("输入非法，请输入数字。")
            continue

        if value <= 0:
            print("输入非法，请输入大于 0 的数字。")
            continue

        return value


def calculate_bmi(height_cm: float, weight_kg: float) -> float:
    height_m = height_cm / 100
    return weight_kg / (height_m * height_m)


def classify_bmi(bmi: float) -> str:
    if bmi < 18.5:
        return "偏瘦"
    if bmi < 24:
        return "正常"
    if bmi < 28:
        return "超重"
    return "肥胖"


def print_bmi_result(height_cm: float, weight_kg: float) -> None:
    bmi = calculate_bmi(height_cm, weight_kg)
    category = classify_bmi(bmi)

    print(f"你的 BMI 是: {bmi:.2f}")
    print(f"身体状态: {category}")


def main() -> None:
    print("BMI 计算器启动。任意输入处输入 q 可退出。")

    while True:
        height_cm = prompt_positive_number("身高 cm")
        if height_cm is None:
            break

        weight_kg = prompt_positive_number("体重 kg")
        if weight_kg is None:
            break

        print_bmi_result(height_cm, weight_kg)
        print()

    print("已退出 BMI 计算器。")
