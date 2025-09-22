name = "harry"
print(f"Hello, {name} you work is very nice" )


letter = '''Dear <|Name|>,
        You are selected!
        <|Date|>
        Thanks & Regards,
        Tirth Vaghasiya'''

print(letter.replace("<|Date|>","24/09/2080").replace("<|Name|>", name))


a = "This  is  a  string"
print(a.find("string"))  
print(a.replace("  ", " "))  # Replaces double spaces with single space
 
 
b = "This is a string,\n\tThis is a new line\nthank you."
print(b)