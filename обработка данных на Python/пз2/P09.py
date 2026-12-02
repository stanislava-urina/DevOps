def piggy_bank(start=0):
    balance = start
    while True:
        delta = yield balance
        if delta is None:
            continue
        if delta == "stop":
            return balance
        if balance + delta >= 0:
            balance += delta
bank = piggy_bank(5)
print(next(bank)) # 5
print(bank.send(10)) # 15
print(bank.send(-20)) # 15: кредит не выдан
print(bank.send(-4)) # 11
print(next(bank)) # 11
# bank.send("stop") вызывает StopIteration с value == 11.
# После этого next(bank, "закрыто") вернёт "закрыто".
try:
    bank.send('stop')
except StopIteration as it:
    print(f'Итого: {it.value}')

print(next(bank))