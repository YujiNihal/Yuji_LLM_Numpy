from pathlib import Path
data_path = Path(__file__).parent.parent / "data.txt"
with open (data_path,"r",encoding="utf-8") as f:
    data=f.read()
char = sorted(set(data))
stoi={}
itos={}
for i,c in enumerate(char):
    stoi[c]=i
    itos[i]=c
def encode(s):
    numbers=[]
    for ch in s:
        numbers.append(stoi[ch])
    return numbers
def decode(s):
    string=""
    for i in s:
        string+=itos[i]
    return string
if __name__ == "__main__":
    print("Characters in the text:", len(data))
    print("Different characters:", len(char))
    print(encode("hello"))
    print(decode(encode("hello")))