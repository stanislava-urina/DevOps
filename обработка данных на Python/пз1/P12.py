class CryMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        is_abstract = namespace.get("abstract", False)

        if not is_abstract:
            cry = namespace.get("battle_cry")
            if not isinstance(cry, str) or not cry.strip():
                raise TypeError(f"Класс {name} обязан объявить battle_cry.")

        return super().__new__(mcls, name, bases, namespace, **kwargs)


class Boss(metaclass=CryMeta):
    abstract = True


class Dragon(Boss):
    battle_cry = "Верните мои дедлайны!"

class Pupunya(Dragon):
    battle_cry = '   '


print(type(Dragon) is CryMeta)
print(type(Dragon()) is Dragon)
print("Dragon создан успешно!")