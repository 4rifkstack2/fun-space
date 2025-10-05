class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None


class LinkedList:
    def __init__(self):
        self.head = None

    def PrintList(self):
        temp = self.head
        if temp is None:
            print("Playlist Kosong!!")
            return
        while temp:
            print(temp.data, end=" ")
            temp = temp.next
            if temp:
                print("<->", end=" ")
        print()

    def insert_end(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            return
        else:
            n = self.head
            while n.next is not None:
                n = n.next
            n.next = new
            new.prev = n

    def del_end(self):
        if self.head is None:
            print("Playlist kosong, tidak ada yang dihapus.")
            return
        if self.head.next is None:
            print(f"Lagu '{self.head.data}' dihapus dari playlist.")
            self.head = None
            return
        temp = self.head
        while temp.next is not None:
            temp = temp.next
        print(f"Lagu '{temp.data}' dihapus dari playlist.")
        temp.prev.next = None
        temp = None

    def play_first(self):
        if self.head:
            print("Now Playing:", self.head.data)
        else:
            print("Playlist kosong, tidak ada lagu yang dimainkan.")


def main():
    playlist = LinkedList()
    while True:
        print("\n=========== Media Player Playlist ===========")
        print("1. Tambah Lagu")
        print("2. Hapus Lagu Terakhir")
        print("3. Lihat Playlist")
        print("4. Mainkan Lagu Pertama")
        print("5. Exit")
        choice = input("Masukkan pilihan: ")

        if choice == "1":
            song = input("Masukkan judul lagu: ")
            playlist.insert_end(song)
        elif choice == "2":
            playlist.del_end()
        elif choice == "3":
            playlist.PrintList()
        elif choice == "4":
            playlist.play_first()
        elif choice == "5":
            print("Keluar dari program.")
            break
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
