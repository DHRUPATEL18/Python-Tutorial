import os
def main():
    folder = "IMG"
    for count, filename in enumerate(os.listdir(folder)):
        dst = f"{count + 1}.jpg"
        src = f"{folder}/{filename}"
        dst = f"{folder}/{dst}"

        os.rename(src, dst)

main()
