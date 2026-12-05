class james_bond:
    writer = "Ian Fleming"
    def __init__(self) -> None:
        print(f"author of james bond is {self.writer}")

    j = 7


class franchise(james_bond):
    def __init__(self) -> None:
        super().__init__() # This will call the constructor of the parent class james_bond
        print("franchise of james bond is james bond 007")

    james = 7

jb = franchise()
print(jb.james)


j = "james bond"
print(j.split(" "))

