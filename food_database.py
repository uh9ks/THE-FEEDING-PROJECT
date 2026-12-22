
import csv
from pathlib import Path

# このファイルと同じ場所にある foods.csv を読み込む
DATA_FILE = Path(__file__).parent / "foods.csv"


def load_foods():
    """食品データをCSVから読み込む"""
    foods = []

    with DATA_FILE.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            food = {
                "food_id": row["food_id"],
                "name": row["name"],
                "category": row["category"],
                "kcal": float(row["kcal"]),
                "protein": float(row["protein"]),
                "fat": float(row["fat"]),
                "carbs": float(row["carbs"]),
                "fiber": float(row["fiber"]),
                "source": row["source"],
            }
            foods.append(food)

    return foods


def calculate_nutrition(food, grams):
    """指定した重量に応じて栄養素を計算する"""
    ratio = grams / 100

    return {
        "kcal": food["kcal"] * ratio,
        "protein": food["protein"] * ratio,
        "fat": food["fat"] * ratio,
        "carbs": food["carbs"] * ratio,
        "fiber": food["fiber"] * ratio,
    }


if __name__ == "__main__":
    foods = load_foods()

    print("=== THE FEEDING PROJECT ===")
    print("FOOD DATABASE")
    print("--------------------------")

    for food in foods:
        print(f'{food["name"]} ({food["food_id"]})')

    # ご飯150gの栄養を計算してみる
    rice = foods[0]
    result = calculate_nutrition(rice, 150)

    print("\n【ご飯150gの栄養情報】")
    print(f'カロリー：{result["kcal"]:.1f} kcal')
    print(f'たんぱく質：{result["protein"]:.1f} g')
    print(f'脂質：{result["fat"]:.1f} g')
    print(f'炭水化物：{result["carbs"]:.1f} g')
    print(f'食物繊維：{result["fiber"]:.1f} g')
