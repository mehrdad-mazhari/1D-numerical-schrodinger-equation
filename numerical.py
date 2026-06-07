import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
import freeparticle
import diracdelta
import coloumb
import normosci

class App:
    def __init__(self, root):
        
        self.root = root
        self.root.title("Option Selector")
        self.root.geometry("1500x800")
        # Notes section
        notes_frame = tk.Frame(root)
        notes_frame.pack(side="bottom", fill="x", padx=10, pady=20)

        tk.Label(notes_frame, text="Notes:", font=("Arial", 20, "bold")).pack(anchor="w")

        self.notes_text = tk.Text(notes_frame, height=10, width=100)
        self.notes_text.pack()
        self.notes_text.insert(tk.END,
            "• THESE MODEL ARE FOR A CLOSE BOX , ALSO THE GROUND STATE IS CONCIDERED Ψ1\n"
            "• For each selected model and graph a file will be made of the numbers in you folder\n"
            "• Every time you press submit it RESETS the files\n"
            "• For saving Ψ choose single mode and only the selected Ψ would be saved this was for saving time\n"
            "• This code WOULD WORK FOR UP TO 10^4 GRID POINTS but it might take a long time\n"
            "• IF THE CODE HAS ANY BUGS PLEASE CONTACT ME AT mehrdadmaz@proton.me\n"
        )
        self.notes_text.config(state="disabled") 

        #line 0
        line0 = tk.Frame(root)
        line0.pack(pady=10, anchor="w", padx=60)
        tk.Label(line0, text="Numbers of grid points(MAX:10^3):").pack(side="left")
        self.n_entry = tk.Entry(line0, width=15)
        self.n_entry.pack(side="left", padx=5)

        #line 1
        line1 = tk.Frame(root)
        line1.pack(pady=10, anchor="w", padx=60)

        tk.Label(line1, text="potential models(multiple models can be selected!):").pack(side="left", padx=(0, 10))

        self.line1_vars = []
        var = tk.BooleanVar()
        cb = tk.Checkbutton(line1, text="Free particle", variable=var)
        cb.pack(side="left", padx=5)
        self.line1_vars.append(var)
        var = tk.BooleanVar()
        cb = tk.Checkbutton(line1, text="Coulomb Model", variable=var)
        cb.pack(side="left", padx=5)
        self.line1_vars.append(var)
        var = tk.BooleanVar()
        cb = tk.Checkbutton(line1, text="Harmonic Oscillator", variable=var)
        cb.pack(side="left", padx=5)
        self.line1_vars.append(var)
        var = tk.BooleanVar()
        cb = tk.Checkbutton(line1, text="Dirac delta Function", variable=var)
        cb.pack(side="left", padx=5)
        self.line1_vars.append(var)

        #line 2
        line2 = tk.Frame(root)
        line2.pack(pady=10, anchor="w", padx=60)
        tk.Label(line2, text="Graph type:").pack(side="left", padx=(0, 10))

        self.line2_var = tk.IntVar(value=1)

        rb1 = tk.Radiobutton(
            line2, text="Energy", variable=self.line2_var, value=1,
            command=self.update_line3_visibility
        )
        rb1.pack(side="left", padx=5)

        rb2 = tk.Radiobutton(
            line2, text="Ψ", variable=self.line2_var, value=2,
            command=self.update_line3_visibility
        )
        rb2.pack(side="left", padx=5)

        rb3 = tk.Radiobutton(
            line2, text="Relative probability density", variable=self.line2_var, value=3,
            command=self.update_line3_visibility
        )
        rb3.pack(side="left", padx=5)


        self.line3_frame = tk.Frame(root, bd=1, relief="solid", padx=60, pady=10)

        line3_options = tk.Frame(self.line3_frame)
        line3_options.pack(anchor="w")

        tk.Label(line3_options, text="Which states:").pack(side="left", padx=(0, 10))

        self.line3_var = tk.StringVar(value="")

        for value in ["All", "Single", "Range", "Selective"]:
            rb = tk.Radiobutton(
                line3_options,
                text=f" {value}",
                variable=self.line3_var,
                value=value,
                command=self.update_line3_content
            )
            rb.pack(side="left", padx=5)

        # Dynamic area under line 3
        self.line3_content = tk.Frame(self.line3_frame)
        self.line3_content.pack(anchor="w", pady=(10, 0))

        # Keep references to widgets/entries
        self.b_entry = None
        self.c_entry1 = None
        self.c_entry2 = None
        self.d_entry = None

        # submit
        submit_frame = tk.Frame(root)
        submit_frame.pack(pady=20)

        tk.Button(submit_frame, text="Submit", command=self.submit).pack()

        # results
        self.result_text = tk.Text(root, height=10, width=80)
        self.result_text.pack(padx=10, pady=10)

        self.update_line3_visibility()

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def update_line3_visibility(self):
        if self.line2_var.get() == 2 or self.line2_var.get() == 3 :
            self.line3_frame.pack(pady=10, anchor="w", padx=10, fill="x")
        else:
            self.line3_frame.pack_forget()
            self.line3_var.set("")
            self.clear_frame(self.line3_content)

    def update_line3_content(self):
        self.clear_frame(self.line3_content)

        choice = self.line3_var.get()

        if choice == "All":
            tk.Label(
                self.line3_content,
                text="CAUTION: May take time for high number of grid point!"
            ).pack(anchor="w")

        elif choice == "Single":
            tk.Label(self.line3_content, text="Which specific state you want to be shown").pack(side="left")
            self.b_entry = tk.Entry(self.line3_content, width=15)
            self.b_entry.pack(side="left", padx=5)

        elif choice == "Range":
            tk.Label(self.line3_content, text="From:").pack(side="left")
            self.c_entry1 = tk.Entry(self.line3_content, width=10)
            self.c_entry1.pack(side="left", padx=5)

            tk.Label(self.line3_content, text="to").pack(side="left", padx=5)

            self.c_entry2 = tk.Entry(self.line3_content, width=10)
            self.c_entry2.pack(side="left", padx=5)

        elif choice == "Selective":
            tk.Label(
                self.line3_content,
                text="Enter your selected states separated by spaces:"
            ).pack(side="left")
            self.d_entry = tk.Entry(self.line3_content, width=30)
            self.d_entry.pack(side="left", padx=5)

    def get_n(self):
        try:
            return float(self.n_entry.get())
        except ValueError:
            raise ValueError("Grid points must be a valid number.")

    def submit(self):
        self.result_text.delete("1.0", tk.END)
        psis=[]
        try:
            n = self.get_n()
        except ValueError as e:
            messagebox.showerror("Error", str(e))
            return

        # Line 1 selected options
        selected_line1 = [
            i+1
            for i, var in enumerate(self.line1_vars)
            if var.get()
        ]

        # Line 2 selected option
        line2_choice = self.line2_var.get()

        result = {
            "Grid points": n,
            "Selected Model": selected_line1,
            "Selected Graph": f"Option {line2_choice}"
        }

        if line2_choice == 2 or line2_choice==3:
            line3_choice = self.line3_var.get()
            result["Shown Ψ"] = f"{line3_choice}" if line3_choice else "None"

            if line3_choice == "All":
                result["note"] = "All"
                psis=["All"]

            elif line3_choice == "Single":
                if not self.b_entry or not self.b_entry.get().strip():
                    messagebox.showerror("Error", "Please enter a state")
                    return

                try:
                    value = int(self.b_entry.get())
                    psis=[value]
                except ValueError:
                    messagebox.showerror("Error", "Please enter a state")
                    return

                if value > n-1 or value < 1:
                    messagebox.showerror(
                        "Error",
                        f"Your selcted state must be between 1 and {n-1} in our models {n} and 0 are boundries."
                    )
                    return

                result["state number"] = value

            elif line3_choice == "Range":
                if (not self.c_entry1 or not self.c_entry1.get().strip() or
                        not self.c_entry2 or not self.c_entry2.get().strip()):
                    messagebox.showerror("Error", "Please enter both states.")
                    return

                try:
                    value1 = int(self.c_entry1.get())
                    value2 = int(self.c_entry2.get())
                    psis=["range",value1,value2]
                except ValueError:
                    messagebox.showerror("Error", "Your state must be valid numbers.")
                    return

                result["state Range"] = [value1, value2]

            elif line3_choice == "Selective":
                if not self.d_entry or not self.d_entry.get().strip():
                    messagebox.showerror("Error", "Please enter your state numbers.")
                    return

                try:
                    arr = [int(x) for x in self.d_entry.get().split()]
                    psis=arr
                except ValueError:
                    messagebox.showerror(
                        "Error",
                        "Selective must contain only numbers separated by spaces."
                    )
                    return

                result["Selected state"] = arr
    

        # Show results
        for key, value in result.items():
            self.result_text.insert(tk.END, f"{key}: {value}\n")
        
        #ploting
        plotoptions={1 : lambda:freeparticle.calc(int(n+1),line2_choice,psis),2 : lambda:coloumb.calc(int(n+1),line2_choice,psis) 
        , 3 : lambda:normosci.calc(int(n+1),line2_choice,psis) , 4 : lambda:diracdelta.calc(int(n+1),line2_choice,psis) }
        nselect=len(selected_line1)
        plt.figure(figsize=(18,10))

        for i,opt in enumerate(selected_line1,1):
            plt.subplot(1,nselect,i)
            plotoptions[opt]()
        plt.tight_layout()
        plt.show()

root = tk.Tk()
app = App(root)
root.mainloop()
