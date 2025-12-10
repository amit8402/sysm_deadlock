import tkinter as tk
from tkinter import messagebox, ttk
from logic import ResourceGraph


class RAGUI:

    def __init__(self, root):
        self.root = root
        self.root.title("Resource Allocation Graph Simulator")
        self.root.geometry("1100x650")
        self.root.configure(bg="#1e1e1e")

        # Top Title Bar
        header = tk.Label(
            root,
            text=" Resource Allocation Graph Simulator ",
            font=("Segoe UI", 20, "bold"),
            bg="#1e90ff",
            fg="white",
            pady=10
        )
        header.pack(fill="x")

        # Main frame
        main_frame = tk.Frame(root, bg="#1e1e1e")
        main_frame.pack(fill="both", expand=True, pady=20)

        # Left Control Panel
        control_frame = tk.Frame(main_frame, bg="#1e1e1e")
        control_frame.pack(side="left", padx=20, anchor="n")

        # Canvas Area
        self.canvas = tk.Canvas(
            main_frame,
            bg="#ffffff",
            bd=2,
            relief="groove",
            width=700,
            height=550
        )
        self.canvas.pack(side="right", padx=20)

        # Graph Data
        self.graph = ResourceGraph()
        self.process_count = 0
        self.resource_count = 0

        # Control Panel UI
        self.create_controls(control_frame)

    def modern_button(self, parent, text, command, bg="#0078d7"):
        return tk.Button(
            parent,
            text=text,
            command=command,
            bg=bg,
            fg="white",
            font=("Segoe UI", 11, "bold"),
            width=15,
            relief="raised",
            bd=3,
            activebackground="#005a9e"
        )

    def create_controls(self, frame):
        title = tk.Label(
            frame,
            text="Controls",
            font=("Segoe UI", 16, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        title.pack(pady=10)

        # Add buttons
        self.modern_button(frame, "Add Process", self.add_process, "#28a745").pack(pady=5)
        self.modern_button(frame, "Add Resource", self.add_resource, "#17a2b8").pack(pady=5)

        # Dropdown UI
        tk.Label(frame, text="Select Process:", bg="#1e1e1e", fg="white", font=("Segoe UI", 11)).pack(pady=2)
        self.process_var = tk.StringVar()
        self.process_menu = ttk.Combobox(frame, textvariable=self.process_var, width=18)
        self.process_menu.pack(pady=5)

        tk.Label(frame, text="Select Resource:", bg="#1e1e1e", fg="white", font=("Segoe UI", 11)).pack(pady=2)
        self.resource_var = tk.StringVar()
        self.resource_menu = ttk.Combobox(frame, textvariable=self.resource_var, width=18)
        self.resource_menu.pack(pady=5)

        # Action Buttons
        self.modern_button(frame, "Request", self.request, "#ffc107").pack(pady=7)
        self.modern_button(frame, "Allocate", self.allocate, "#17a2b8").pack(pady=7)
        self.modern_button(frame, "Check Deadlock", self.check_deadlock, "#dc3545").pack(pady=10)
        self.modern_button(frame, "Undo", self.undo_last, "#6c757d").pack(pady=5)
        self.modern_button(frame, "Clear All", self.clear_graph, "#343a40").pack(pady=5)

    def update_menus(self):
        items = list(self.graph.nodes.keys())
        self.process_menu["values"] = [i for i in items if i.startswith("P")]
        self.resource_menu["values"] = [i for i in items if i.startswith("R")]

    def add_process(self):
        self.process_count += 1
        pid = f"P{self.process_count}"
        x, y = 150, 50 + self.process_count * 80

        # Fancy Node
        self.canvas.create_oval(x, y, x+60, y+60, fill="#87cefa", outline="#1e90ff", width=3)
        self.canvas.create_text(x+30, y+30, text=pid, font=("Segoe UI", 12, "bold"))

        self.graph.add_process(pid, (x+30, y+30))
        self.update_menus()

    def add_resource(self):
        self.resource_count += 1
        rid = f"R{self.resource_count}"
        x, y = 450, 50 + self.resource_count * 80

        # Fancy Node
        self.canvas.create_rectangle(x, y, x+60, y+60, fill="#90ee90", outline="#2e8b57", width=3)
        self.canvas.create_text(x+30, y+30, text=rid, font=("Segoe UI", 12, "bold"))

        self.graph.add_resource(rid, (x+30, y+30))
        self.update_menus()

    def request(self):
        p = self.process_var.get()
        r = self.resource_var.get()

        if not p or not r:
            messagebox.showwarning("Missing Input", "Please select a process and resource.")
            return

        x1, y1 = self.graph.nodes[p]
        x2, y2 = self.graph.nodes[r]

        # Smooth Request Line
        self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, fill="#007bff", width=3)
        self.graph.add_request(p, r)

    def allocate(self):
        p = self.process_var.get()
        r = self.resource_var.get()

        if not p or not r:
            messagebox.showwarning("Missing Input", "Please select a process and resource.")
            return

        x1, y1 = self.graph.nodes[r]
        x2, y2 = self.graph.nodes[p]

        # Smooth Allocation Line
        self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, fill="#28a745", width=3)
        self.graph.add_allocation(r, p)

    def undo_last(self):
        if not self.graph.edges:
            messagebox.showinfo("Undo", "No actions to undo.")
            return

        self.graph.edges.pop()
        self.canvas.delete("all")
        self.redraw()

    def clear_graph(self):
        self.canvas.delete("all")
        self.graph.edges.clear()
        self.graph.nodes.clear()
        self.process_count = 0
        self.resource_count = 0
        self.update_menus()
        messagebox.showinfo("Reset", "All nodes cleared!")

    def redraw(self):
        for node, (x, y) in self.graph.nodes.items():
            if node.startswith("P"):
                self.canvas.create_oval(x-30, y-30, x+30, y+30, fill="#87cefa", outline="#1e90ff", width=3)
            else:
                self.canvas.create_rectangle(x-30, y-30, x+30, y+30, fill="#90ee90", outline="#2e8b57", width=3)
            self.canvas.create_text(x, y, text=node, font=("Segoe UI", 12, "bold"))

        for a, b in self.graph.edges:
            x1, y1 = self.graph.nodes[a]
            x2, y2 = self.graph.nodes[b]
            color = "#007bff" if a.startswith("P") else "#28a745"
            self.canvas.create_line(x1, y1, x2, y2, arrow=tk.LAST, width=3, fill=color)

    def check_deadlock(self):
        if self.graph.detect_deadlock():
            messagebox.showerror("DEADLOCK", "🔴 Deadlock Detected!")
        else:
            messagebox.showinfo("SAFE", "🟢 No Deadlock Found.")


def start():
    root = tk.Tk()
    RAGUI(root)
    root.mainloop()
