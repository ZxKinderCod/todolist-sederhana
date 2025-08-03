def hapus_tugas (todo_list):
          if len(todo_list) == 0:
            print("Belum ada tugas yang bisa dihapus!")
          else:
            print("\n=== DAFTAR TUGAS ===")
            for i, tugas in enumerate(todo_list, start=1):
                print(f"{i}. {tugas}")
            try:
                nomor = int(input("Masukkan nomor tugas yang ingin dihapus: "))
                if 1 <= nomor <= len(todo_list):
                    tugas_dihapus = todo_list.pop(nomor - 1)
                    print(f"Tugas '{tugas_dihapus}' berhasil dihapus!")
                else:
                    print("Nomor tugas tidak valid!")
            except ValueError:
                print("Input harus berupa angka!")