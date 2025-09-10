import tkinter as tk
from tkinter import ttk, messagebox

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Gestor de Datos - Ejemplo GUI Básica")
        self.geometry("620x420")
        self.minsize(560, 380)

        # ====== ESTILO ======
        self.style = ttk.Style(self)
        preferred = "clam" if "clam" in self.style.theme_names() else self.style.theme_use()
        self.style.theme_use(preferred)

        # ====== CONTENEDOR PRINCIPAL ======
        root = ttk.Frame(self, padding=12)
        root.pack(fill=tk.BOTH, expand=True)
        root.columnconfigure(1, weight=1)
        root.rowconfigure(3, weight=1)

        # ====== TÍTULO ======
        self.lbl_title = ttk.Label(root, text="Gestor de Datos", font=("Segoe UI", 16, "bold"))
        self.lbl_title.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 10))

        # ====== ENTRADA ======
        ttk.Label(root, text="Nuevo dato:").grid(row=1, column=0, sticky="w")
        self.var_texto = tk.StringVar()
        self.entry_texto = ttk.Entry(root, textvariable=self.var_texto)
        self.entry_texto.grid(row=1, column=1, sticky="ew", padx=(6, 6))
        self.entry_texto.bind("<Return>", self.on_add)

        self.btn_add = ttk.Button(root, text="Agregar", command=self.on_add)
        self.btn_add.grid(row=1, column=2, sticky="ew")

        # ====== LISTA / TABLA ======
        self.tree = ttk.Treeview(root, columns=("dato",), show="headings", selectmode="extended")
        self.tree.heading("dato", text="Dato")
        self.tree.column("dato", width=300, anchor="w")
        self.tree.bind("<Double-1>", self.on_tree_double_click)

        vsb = ttk.Scrollbar(root, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(root, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree.grid(row=3, column=0, columnspan=3, sticky="nsew", pady=(10, 0))
        vsb.grid(row=3, column=3, sticky="nsw", padx=(4, 0))
        hsb.grid(row=4, column=0, columnspan=3, sticky="ew")

        # ====== BOTONES DE ACCIÓN ======
        actions = ttk.Frame(root)
        actions.grid(row=5, column=0, columnspan=3, sticky="ew", pady=(10, 0))
        actions.columnconfigure(0, weight=1)
        actions.columnconfigure(1, weight=0)
        actions.columnconfigure(2, weight=0)

        self.btn_clear = ttk.Button(actions, text="Limpiar", command=self.on_clear)
        self.btn_clear.grid(row=0, column=1, sticky="e", padx=(0, 6))

        self.btn_exit = ttk.Button(actions, text="Salir", command=self.destroy)
        self.btn_exit.grid(row=0, column=2, sticky="e")

        # ====== ESTADO ======
        self.var_status = tk.StringVar(value="Listo.")
        self.lbl_status = ttk.Label(root, textvariable=self.var_status, relief=tk.SUNKEN, anchor="w")
        self.lbl_status.grid(row=6, column=0, columnspan=3, sticky="ew", pady=(10, 0))

        self.entry_texto.focus_set()

    def on_add(self, event=None):
        texto = self.var_texto.get().strip()
        if not texto:
            self.flash_status("No hay nada que agregar. Escribe un texto.")
            self.entry_texto.focus_set()
            return
        self.tree.insert("", tk.END, values=(texto,))
        self.var_texto.set("")
        self.entry_texto.focus_set()
        self.flash_status("Elemento agregado.")

    def on_clear(self):
        selected = self.tree.selection()
        if selected:
            for iid in selected:
                self.tree.delete(iid)
            self.flash_status("Elemento(s) seleccionado(s) eliminado(s).")
        else:
            if not self.var_texto.get():
                if self.tree.get_children():
                    if messagebox.askyesno("Confirmar", "¿Deseas borrar todos los elementos de la lista?"):
                        for iid in self.tree.get_children():
                            self.tree.delete(iid)
                        self.flash_status("Lista vaciada.")
                else:
                    self.flash_status("Nada que limpiar.")
            else:
                self.var_texto.set("")
                self.flash_status("Entrada limpiada.")
        self.entry_texto.focus_set()

    def on_tree_double_click(self, event):
        item = self.tree.identify_row(event.y)
        if not item:
            return
        valor_actual = self.tree.item(item, "values")[0]
        nuevo = self.prompt_edit(valor_actual)
        if nuevo is not None:
            self.tree.item(item, values=(nuevo.strip(),))
            self.flash_status("Elemento actualizado.")

    def prompt_edit(self, valor):
        dlg = tk.Toplevel(self)
        dlg.title("Editar elemento")
        dlg.transient(self)
        dlg.grab_set()
        dlg.resizable(False, False)

        ttk.Label(dlg, text="Editar texto:").grid(row=0, column=0, padx=12, pady=(12, 6), sticky="w")
        var = tk.StringVar(value=valor)
        entry = ttk.Entry(dlg, textvariable=var, width=50)
        entry.grid(row=1, column=0, padx=12, pady=(0, 12))
        entry.focus_set()

        btns = ttk.Frame(dlg)
        btns.grid(row=2, column=0, padx=12, pady=(0, 12), sticky="e")
        ttk.Button(btns, text="Cancelar", command=dlg.destroy).grid(row=0, column=0, padx=(0, 6))
        ttk.Button(btns, text="Guardar", command=lambda: dlg.destroy()).grid(row=0, column=1)

        entry.bind("<Return>", lambda e: dlg.destroy())
        entry.bind("<Escape>", lambda e: dlg.destroy())

        self.wait_window(dlg)
        return var.get()

    def flash_status(self, text):
        self.var_status.set(text)
        self.after(3000, lambda: self.var_status.set("Listo."))

if __name__ == "__main__":
    app = App()
    app.mainloop()
