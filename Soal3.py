import re

def read_words_from_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            text = f.read().lower()

            words = re.findall(r'\b\w+\b', text)
            return set(words)
    except FileNotFoundError:
        print(f"Error: File '{filename}' tidak ditemukan.")
        return None
    except Exception as e:
        print(f"Error saat membaca file '{filename}': {e}")
        return None

def main():
    file1 = input("Masukkan nama file pertama: ")
    file2 = input("Masukkan nama file kedua: ")

    words1 = read_words_from_file(file1)
    words2 = read_words_from_file(file2)

    if words1 is None or words2 is None:
        print("Program dihentikan karena file tidak bisa dibaca.")
        return

    common_words = words1 & words2

    if common_words:
        print("Kata-kata yang muncul pada kedua file:")
        for word in sorted(common_words):
            print(word)
    else:
        print("Tidak ada kata yang sama pada kedua file.")

if __name__ == "__main__":
    main