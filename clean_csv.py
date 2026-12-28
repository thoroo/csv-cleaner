
import io
import os
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
import pandas as pd
import msoffcrypto

def main():
    # Create a Tkinter root window (hidden)
    root = tk.Tk()
    root.withdraw()
    root.title("Rengör medlemslista")

    # Step 1: Open file dialog to select the Excel file
    file_path = filedialog.askopenfilename(
        title="Välj ut medlemslistan",
        filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")]
    )

    if file_path:
        password = simpledialog.askstring(
            "Lösenord", "Ange lösenord för filen", show="*"
        )

        if not password:
            messagebox.showerror("Error", "Inget lösenord angivet.")
            return

        try:
            xlsx_decrypted = io.BytesIO()
            print(file_path)

            with open(file_path, "rb") as file:
                xlsx_file = msoffcrypto.OfficeFile(file)
                xlsx_file.load_key(password=password)
                xlsx_file.decrypt(xlsx_decrypted)

            df = pd.read_excel(xlsx_decrypted)

        except Exception as e:
            messagebox.showerror("Error", f"Fel vid laddning av fil: {e}")
            return

    if not file_path:
        messagebox.showerror("Error", "Ingen fil vald. Stänger ner.")
        return

    # Step 3: Select specific columns and rename them
    df = df.iloc[:, [2, 1]]
    df.columns = ["email", "name"]

    # Step 4: Save the cleaned data to a new CSV file
    output_file_path = os.path.splitext(file_path)[0] + "_cleaned.csv"
    df.to_csv(output_file_path, index=False, mode='w')
    messagebox.showinfo("Klart!", f"Rengjort och sparat medlemslistan som CSV-fil: '{output_file_path}'")
if __name__ == "__main__":
    main()




