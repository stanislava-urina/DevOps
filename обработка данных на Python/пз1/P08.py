def meme_rating(votes: list[str]) -> list[tuple[str, int]]:
    k = {}
    for i in votes:
        if i not in k:
            k[i] = 0
        k[i]+=1
    return sorted(k.items(), key=lambda x: x[-1], reverse=True)

print(meme_rating(["утка", "кот", "утка", "гусь", "кот"]))
# [("утка", 2), ("кот", 2), ("гусь", 1)
print(meme_rating(["z", "a"]))
# [("z", 1), ("a", 1)]
print(meme_rating([]))
print(meme_rating(["утка", "кот", "собака", "гаст", "крот"]))
print(meme_rating(["утка", "кот", "собака", "гаст", "Гаст"]))