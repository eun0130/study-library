gold = ["urgent", "normal", "normal", "urgent", "spam",
        "normal", "urgent", "normal", "spam", "normal"]
pred = ["urgent", "normal", "urgent", "normal", "spam",
        "normal", "urgent", "normal", "normal", "normal"]

acc = sum(g == p for g, p in zip(gold, pred)) / len(gold)
tp = sum(g == p == "urgent" for g, p in zip(gold, pred))
prec = tp / pred.count("urgent")
rec = tp / gold.count("urgent")
print(f"acc={acc:.2f} precision={prec:.2f} recall={rec:.2f}")