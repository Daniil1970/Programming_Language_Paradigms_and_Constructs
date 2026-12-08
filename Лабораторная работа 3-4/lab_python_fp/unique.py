class Unique:
    def __init__(self, items, **kwargs):
        self.items = iter(items)
        self.ignore_case = kwargs.get("ignore_case", False)
        self.seen = []

    def __iter__(self):
        return self

    def __next__(self):
        for item in self.items:
            key = item
            if self.ignore_case and isinstance(item, str):
                key = item.casefold()
            if key not in self.seen:
                self.seen.append(key)
                return item
        raise StopIteration


if __name__ == "__main__":
    if __package__:
        from .gen_random import gen_random
    else:
        from gen_random import gen_random

    words = ["a", "A", "b", "B", "a", "A", "b", "B"]
    print(list(Unique([1, 1, 2, 2])))
    print(list(Unique(gen_random(10, 1, 3))))
    print(list(Unique(words)))
    print(list(Unique(words, ignore_case=True)))
