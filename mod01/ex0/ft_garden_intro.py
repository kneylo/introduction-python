#!/usr/bin/env python3   
#or "#!/usr/bin/python3" if python3 is for sure installed there if not use mainly the first one
#up there is a shebang, to make the file executable by the os with chmod + x and not just by python3

def ft_garden_intro() -> None:
	name: str = "Rose"
	height: int = 25
	age: int = 30
	print(
		"=== Welcome to My Garden ===\n"
		f"Plant: {name}\n"
		f"Height: {height}cm\n"
		f"Age: {age} days\n\n"
		"=== End of Program ==="
	)


if __name__ == "__main__":
	ft_garden_intro()