def update_tugas(todo_list):
  if len(todo_list) == 0:
            print("Belum ada tugas yang bisa diupdate!")
  else:
            print("\n=== DAFTAR TUGAS ===")
            for i, tugas in enumerate(todo_list, start=1):
                print(f"{i}. {tugas}")
            try:
                nomor = int(input("Masukkan nomor tugas yang ingin diupdate: "))
                if 1 <= nomor <= len(todo_list):
                    tugas_baru = input("Masukkan tugas baru: ")
                    todo_list[nomor - 1] = tugas_baru
                    print("Tugas berhasil diupdate!")
                else:
                    print("Nomor tugas tidak valid!")
            except ValueError:
                print("Input harus berupa angka!")