import tkinter as tk
from tkinter import ttk  # Widgets temáticos

class Main(tk.Tk):

    def __init__(self) -> None:
        super().__init__()
        # Simula los datos provenientes de una BD
        self.data = [("Salami", "220.00", "99"), ("Refresco", "90", "10lb")]

        # Añade el título
        self.title("Data Table con Treeview")
        self.create_widgets()

    def create_widgets(self):
        # Label y Entry
        self.label_product = tk.Label(self, text="Producto")
        self.label_product.grid(row=0, column=0)
        self.entry_product = tk.Entry(self)
        self.entry_product.grid(row=0, column=1)

        self.label_price = tk.Label(self, text="Precio")
        self.label_price.grid(row=1, column=0)
        self.entry_price = tk.Entry(self)
        self.entry_price.grid(row=1, column=1)

        self.label_qty = tk.Label(self, text="Cantidad")
        self.label_qty.grid(row=2, column=0)
        self.entry_qty = tk.Entry(self)
        self.entry_qty.grid(row=2, column=1)

        # Butón
        button = tk.Button(self, text="Insertar", width=10,
                           height=2, command=self.get_product)
        button.grid(row=3, column=0, columnspan=2)

        # Treeview
        self.tree = ttk.Treeview(self, columns=("col1", "col2"))
        self.tree.column("#0", width=80)
        self.tree.column("col1", width=80, anchor="center")
        self.tree.column("col2", width=80, anchor="center")

        self.tree.heading("#0", text="Product", anchor="center")
        self.tree.heading("col1", text="Price", anchor="center")
        self.tree.heading("col2", text="Qty", anchor="center")

        # Renderiza la tabla
        self.render_table()

        self.tree.grid(row=4, column=0, columnspan=2)

    def get_product(self):
        product = (self.entry_product.get(),
                   self.entry_price.get(), self.entry_qty.get())

        self.data.append(product)
        self.render_table()
        self.clear_inputs()

    def render_table(self):
        self.clear_table()

        for item in self.data:
            self.tree.insert("", "end", text=item[0], values=item[1:])

    def clear_table(self):
      # --- Eliminar todo antes de insertar nuevos datos ---
        for item in self.tree.get_children():
            self.tree.delete(item)

    def clear_inputs(self):
        # --- Elimina todo lo que hay en el input (Entry) desde la posición 0 hasta el final (end) ---
        self.entry_product.delete(0, "end")
        self.entry_price.delete(0, "end")
        self.entry_qty.delete(0, "end")

        self.entry_product.focus()

if __name__ == "__main__":
    app = Main()
    app.mainloop()
