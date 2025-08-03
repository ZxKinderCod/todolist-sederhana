from lihat_tugas import lihat_tugas
from tambah_tugas import tambah_tugas
from update_tugas import update_tugas
from hapus_tugas import hapus_tugas
from keluar import screen_exit
todo_list = []


def menu():
    print("\n=== TO-DO LIST ===")
    print("1. Tambah tugas")
    print("2. Lihat semua tugas")
    print("3. Update tugas")
    print("4. Hapus tugas")
    print("5. Keluar")
    
    pilihan = input("Pilih menu (1-5): ")
    
    if pilihan == "1":
        tambah_tugas(todo_list)

    elif pilihan == "2":
        lihat_tugas(todo_list)
      
    elif pilihan == "3":
        update_tugas(todo_list)
        
    elif pilihan == "4":
        hapus_tugas(todo_list)
        
    elif pilihan == "5":
        screen_exit()
    else:
        print("Pilihan tidak valid!")
        
def main():
    while True :
        menu()

        
if __name__ == "__main__":
   main()