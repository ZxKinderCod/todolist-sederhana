# import main

def lihat_tugas(todo_list):
    if len(todo_list) == 0:
        print("Belum ada tugas!")
    else:
        print("\n=== DAFTAR TUGAS ===")
        for i, tugas in enumerate(todo_list, start=1):
            print(f"{i}. {tugas}")
            
# if __name__ == "__main__":
#    main()