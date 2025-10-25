# pandasとNumPyを使ったシンプルなデータ分析サンプル
# 仮の売上データを作って、月ごとの平均・合計を計算します。
import pandas as pd
import numpy as np

# データ作成
data = {
    "月": ["1月", "2月","2月", "3月", "3月", "1月"],
    "担当者": ["A", "B", "B", "A", "A", "B"],
    "売上": [300000, 280000, 350000, 320000, 400000, 360000]
}

df = pd.DataFrame(data)

# 統計量の計算
summary = df.groupby("月")["売上"].agg(["mean"]).agg(["mean", "sum", "max", "min"])
summary = summary.rename(columns={"mean": "平均売上", "sum": "売上合計", "max": "最大", "min": "最小"})

# 結果を表示
print("===月売り上げサマリー===")
print(summary)
print("\n全体の平均売上", np.mean(df["売上"]))

# csv出力
summary.to_csv("sales_summary.csv", encoding="utf-8-sig")