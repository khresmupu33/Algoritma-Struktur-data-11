## Definisi Kelas ##
## Definisi Kelas BSTNode & BinarySearchTree
## Nama: Khresna Mulia Putra (Khresmupu)
## NRP: 2572032

## Kelas BSTNode ##
# info  : info simpul ini (integer)
# right : reference ke simpul anak kanan (BSTNode)
# left  : reference ke simpul anak kiri (BSTNode)
class BSTNode:
    def __init__(self, info):
        self.right = None
        self.left = None
        self.info = info

## Kelas BinarySearchTree ##
# root : node akar (BSTNode)
class BinarySearchTree:
    def __init__(self):
        self.root = None

    def isEmpty(self):
        return self.root is None

    # Method untuk menambah elemen
    def insertBST(self, key):
        self.root = self._recInsert(self.root, key)

    def _recInsert(self, r, info):
        if r is None:
            r = BSTNode(info)
        elif info < r.info:
            r.left = self._recInsert(r.left, info)
        elif info > r.info:
            r.right = self._recInsert(r.right, info)
        return r

    # Method PreOrder traversal
    def printPreOrder(self):
        if self.isEmpty():
            print("Tree masih kosong.")
        else:
            print("PreOrder : ", end="")
            self._recPreOrder(self.root)
            print()

    def _recPreOrder(self, node):
        if node is not None:
            print(node.info, end=" ")
            self._recPreOrder(node.left)
            self._recPreOrder(node.right)

    # Method PostOrder traversal
    def printPostOrder(self):
        if self.isEmpty():
            print("Tree masih kosong.")
        else:
            print("PostOrder: ", end="")
            self._recPostOrder(self.root)
            print()

    def _recPostOrder(self, node):
        if node is not None:
            self._recPostOrder(node.left)
            self._recPostOrder(node.right)
            print(node.info, end=" ")

    # Method menghitung tinggi pohon
    def treeHeight(self):
        return self._recTreeHeight(self.root)

    def _recTreeHeight(self, node):
        if node is None:
            return -1
        left = self._recTreeHeight(node.left)
        right = self._recTreeHeight(node.right)
        return max(left, right) + 1

    # Method mencari elemen dalam BST
    def search(self, value):
        if self.isEmpty():
            print("Tree masih kosong.")
            return False
        print("Jejak pencarian: ", end="")
        hasil = self._recSearch(self.root, value)
        print()
        return hasil

    def _recSearch(self, node, value):
        if node is None:
            return False
        print(node.info, end=" ")
        if value == node.info:
            return True
        elif value < node.info:
            return self._recSearch(node.left, value)
        else:
            return self._recSearch(node.right, value)

## Program Utama ##
def main():
    bst = BinarySearchTree()
    while True:
        print("=" * 35)
        print("   MENU BINARY SEARCH TREE (BST)")
        print("=" * 35)
        print("1. Tambah elemen")
        print("2. Cetak Elemen PreOrder")
        print("3. Cetak Elemen PostOrder")
        print("4. Hitung tinggi pohon")
        print("5. Search")
        print("0. Keluar")
        print("-" * 35)
        
        pilih = int(input("Masukkan pilihan: "))
        print("-" * 35)
        
        if pilih == 1:
            nilai = int(input("Masukkan elemen yang ingin ditambahkan: "))
            bst.insertBST(nilai)
            print(f"Elemen {nilai} berhasil ditambahkan.")
        elif pilih == 2:
            bst.printPreOrder()
        elif pilih == 3:
            bst.printPostOrder()
        elif pilih == 4:
            tinggi = bst.treeHeight()
            if tinggi == -1:
                print("Tree masih kosong (Tinggi: -1).")
            else:
                print(f"Tinggi pohon saat ini: {tinggi}")
        elif pilih == 5:
            nilai = int(input("Cari Nilai: "))
            ditemukan = bst.search(nilai)
            if ditemukan:
                print(f"Hasil: Nilai {nilai} ditemukan dalam tree.")
            else:
                print(f"Hasil: Nilai {nilai} tidak ditemukan.")
        elif pilih == 0:
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid, silakan masukkan angka 0-5.")
        print()

if __name__ == '__main__':
    main()