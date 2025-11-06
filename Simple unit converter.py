print("🤖B: Hey there, buddy! I’m Bereket AI, your friendly unit converter.")

value = float(input("🤖B: give me a number to convert: "))
option = input("🤖B: And which option shall I perform? ('C2F' or 'M2F'): ")

def convertor(value, option):
    if option.upper() == "C2F":
        result = (value * 9/5) + 32
        return f"{value}°C becomes {result}°F"
    elif option.upper() == "M2F":
        result = value * 3.28084
        return f"{value} becomes {result} feet"
    else:
        return "Hmm... that conversion type doesn’t ring a bell. Try 'C2F' or 'M2F'."

print("🤖B: Wait! my  math is mathing...")
print(convertor(value, option))
print("🤖B: Boom! Done.")
