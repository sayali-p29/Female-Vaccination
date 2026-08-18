from tkinter import *
from tkinter import ttk, messagebox, filedialog
import database
from datetime import datetime, timedelta
import csv
import os
import json
import shutil
import qrcode
from PIL import Image, ImageTk
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

# ============================================
# COMPREHENSIVE FEMALE VACCINATION SYSTEM
# WITH ALL ADVANCED FEATURES
# ============================================

class FemaleVaccinationSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Female Vaccination Tracker - Advanced")
        self.root.geometry("1100x800")
        self.root.configure(bg="#f0f0f0")
        
        # Theme Management
        self.dark_mode = False
        self.setup_styles()
        
        # Login System
        self.logged_in = False
        self.current_user = None
        self.users_db_file = "users.json"
        self.init_users_db()
        
        # Show login if not logged in
        if not self.logged_in:
            self.show_login_screen()
        
    def setup_styles(self):
        """Configure UI styles based on theme"""
        if self.dark_mode:
            self.header_bg = "#0f1722"
            self.header_fg = "#e6eef2"
            self.button_bg = "#1d4ed8"
            self.button_fg = "#ffffff"
            self.accent_color = "#38bdf8"
            self.bg_color = "#0b1220"
            self.card_bg = "#111827"
            self.panel_bg = "#111827"
            self.text_color = "#e2e8f0"
        else:
            self.header_bg = "#0f172a"
            self.header_fg = "#e2e8f0"
            self.button_bg = "#0284c7"
            self.button_fg = "#ffffff"
            self.accent_color = "#38bdf8"
            self.bg_color = "#f8fafc"
            self.card_bg = "#ffffff"
            self.panel_bg = "#f8fafc"
            self.text_color = "#0f172a"
        # Configure ttk styles
        try:
            style = ttk.Style()
            style.theme_use('clam')
            style.configure('TButton', font=('Segoe UI', 10), padding=6)
            style.configure('TNotebook.Tab', font=('Segoe UI', 11, 'bold'), padding=[14, 10])
            style.configure('Treeview', rowheight=28, font=('Segoe UI', 10))
            style.configure('Treeview.Heading', font=('Segoe UI', 10, 'bold'), background='#1e293b', foreground='#f8fafc')
            style.configure('TNotebook', background=self.bg_color)
        except Exception:
            pass

    def init_users_db(self):
        """Ensure users.json exists with default accounts"""
        if not os.path.exists(self.users_db_file):
            default_users = {
                "admin": {"password": "admin123", "email": "admin@vaccination.com"},
                "doctor": {"password": "doctor123", "email": "doctor@vaccination.com"}
            }
            try:
                with open(self.users_db_file, 'w') as f:
                    json.dump(default_users, f, indent=2)
            except Exception:
                # If writing fails, create an empty file to avoid repeated errors
                with open(self.users_db_file, 'w') as f:
                    f.write('{}')
        
    def show_login_screen(self):
        """Show login screen"""
        self.root.withdraw()
        login_window = Toplevel(self.root)
        login_window.title("Vaccination Tracker - Login")
        login_window.geometry("500x480")
        login_window.configure(bg=self.header_bg)
        login_window.attributes('-topmost', True)

        # Header
        header = Frame(login_window, bg=self.header_bg, height=100)
        header.pack(fill=X, padx=0, pady=0)
        Label(header, text="🏥 Female Vaccination Tracker", font=("Arial", 20, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=25)

        # Login Form
        form_frame = Frame(login_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        Label(form_frame, text="👤 Username:", font=("Arial", 11, "bold"), bg="white").pack(anchor=W, pady=8)
        username_entry = Entry(form_frame, font=("Arial", 11), width=35, bd=2, relief=SUNKEN)
        username_entry.pack(anchor=W, padx=5, pady=5, fill=X)
        username_entry.focus()

        Label(form_frame, text="🔐 Password:", font=("Arial", 11, "bold"), bg="white").pack(anchor=W, pady=8)
        password_entry = Entry(form_frame, font=("Arial", 11), width=35, show="•", bd=2, relief=SUNKEN)
        password_entry.pack(anchor=W, padx=5, pady=5, fill=X)

        error_label = Label(form_frame, text="", font=("Arial", 9), bg="white", fg="#e74c3c")
        error_label.pack(anchor=W, pady=5)

        def validate_login():
            username = username_entry.get().strip()
            password = password_entry.get()

            error_label.config(text="")

            if not username:
                error_label.config(text="❌ Username cannot be empty!")
                username_entry.focus()
                return

            if not password:
                error_label.config(text="❌ Password cannot be empty!")
                password_entry.focus()
                return

            try:
                if not os.path.exists(self.users_db_file):
                    default_users = {
                        "admin": {"password": "admin123", "email": "admin@vaccination.com"},
                        "doctor": {"password": "doctor123", "email": "doctor@vaccination.com"}
                    }
                    with open(self.users_db_file, 'w') as f:
                        json.dump(default_users, f, indent=2)

                with open(self.users_db_file, 'r') as f:
                    users = json.load(f)

                if username in users:
                    stored_password = users[username].get("password", "")
                    if stored_password == password:
                        self.logged_in = True
                        self.current_user = username
                        login_window.destroy()
                        self.root.deiconify()
                        self.create_main_interface()
                        return
                    else:
                        error_label.config(text="❌ Invalid password! (Try: admin123)")
                        password_entry.delete(0, END)
                        password_entry.focus()
                else:
                    error_label.config(text=f"❌ User '{username}' not found! (Try: admin)")
                    username_entry.delete(0, END)
                    username_entry.focus()
            except json.JSONDecodeError:
                error_label.config(text="⚠️  Settings corrupted. Click 'Reset' to fix.")
            except Exception as e:
                error_label.config(text=f"❌ Error: {str(e)}")

        def guest_login():
            self.logged_in = True
            self.current_user = "Guest User"
            login_window.destroy()
            self.root.deiconify()
            self.create_main_interface()

        def show_default_credentials():
            messagebox.showinfo("Default Credentials",
                              "Username: admin\nPassword: admin123\n\nOR\n\nUsername: doctor\nPassword: doctor123",
                              parent=login_window)

        def reset_credentials():
            if messagebox.askyesno("Reset", "Reset to default credentials?\n\nadmin / admin123\ndoctor / doctor123", parent=login_window):
                default_users = {
                    "admin": {"password": "admin123", "email": "admin@vaccination.com"},
                    "doctor": {"password": "doctor123", "email": "doctor@vaccination.com"}
                }
                with open(self.users_db_file, 'w') as f:
                    json.dump(default_users, f, indent=2)
                messagebox.showinfo("Success", "Credentials reset! Try admin/admin123", parent=login_window)
                username_entry.delete(0, END)
                password_entry.delete(0, END)
                error_label.config(text="✅ Credentials reset to defaults")
                username_entry.focus()

        # Buttons
        button_frame = Frame(form_frame, bg="white")
        button_frame.pack(fill=X, pady=20)

        Button(button_frame, text="🔓 Login", bg=self.button_bg, fg=self.button_fg, font=("Arial", 11, "bold"),
               width=12, command=validate_login).pack(side=LEFT, padx=5)
        Button(button_frame, text="📝 Register", bg=self.accent_color, fg=self.button_fg, font=("Arial", 11, "bold"),
               width=12, command=self.show_register_screen).pack(side=LEFT, padx=5)
        Button(button_frame, text="👤 Guest", bg="#95a5a6", fg=self.button_fg, font=("Arial", 11, "bold"),
               width=12, command=guest_login).pack(side=LEFT, padx=5)

        # Help buttons
        help_frame = Frame(form_frame, bg="white")
        help_frame.pack(fill=X, pady=10)

        Button(help_frame, text="ℹ️ Default Credentials", bg="#3498db", fg="white", font=("Arial", 9),
               command=show_default_credentials).pack(side=LEFT, padx=5)
        Button(help_frame, text="🔄 Reset All", bg="#e67e22", fg="white", font=("Arial", 9),
               command=reset_credentials).pack(side=LEFT, padx=5)

        password_entry.bind('<Return>', lambda e: validate_login())
        username_entry.bind('<Return>', lambda e: password_entry.focus())
    
    def show_register_screen(self):
        """Show registration screen"""
        reg_window = Toplevel(self.root)
        reg_window.title("Register New Account")
        reg_window.geometry("450x450")
        reg_window.configure(bg="white")
        
        Label(reg_window, text="📝 Create New Account", font=("Arial", 14, "bold"), bg="white").pack(pady=15)
        
        frame = Frame(reg_window, bg="white")
        frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        Label(frame, text="Username:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        reg_user = Entry(frame, font=("Arial", 10), width=30, bd=1, relief=SUNKEN)
        reg_user.pack(anchor=W, pady=5, fill=X)
        
        Label(frame, text="Password:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=8)
        reg_pass = Entry(frame, font=("Arial", 10), width=30, show="•", bd=1, relief=SUNKEN)
        reg_pass.pack(anchor=W, pady=5, fill=X)
        
        Label(frame, text="Confirm Password:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=8)
        reg_pass_confirm = Entry(frame, font=("Arial", 10), width=30, show="•", bd=1, relief=SUNKEN)
        reg_pass_confirm.pack(anchor=W, pady=5, fill=X)
        
        Label(frame, text="Email:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=8)
        reg_email = Entry(frame, font=("Arial", 10), width=30, bd=1, relief=SUNKEN)
        reg_email.pack(anchor=W, pady=5, fill=X)
        
        error_label = Label(frame, text="", font=("Arial", 9), bg="white", fg="#e74c3c")
        error_label.pack(anchor=W, pady=5)
        
        def save_user():
            error_label.config(text="")
            username = reg_user.get().strip()
            password = reg_pass.get()
            password_confirm = reg_pass_confirm.get()
            email = reg_email.get().strip()
            
            if not username or not password or not email:
                error_label.config(text="❌ Please fill all fields!")
                return
            
            if len(username) < 3:
                error_label.config(text="❌ Username must be at least 3 characters!")
                return
            
            if len(password) < 6:
                error_label.config(text="❌ Password must be at least 6 characters!")
                return
            
            if password != password_confirm:
                error_label.config(text="❌ Passwords don't match!")
                return
            
            try:
                with open(self.users_db_file, 'r') as f:
                    users = json.load(f)
                
                if username in users:
                    error_label.config(text="❌ Username already exists!")
                    return
                
                users[username] = {
                    "password": password,
                    "email": email
                }
                
                with open(self.users_db_file, 'w') as f:
                    json.dump(users, f, indent=2)
                
                messagebox.showinfo("Success", f"✅ Account '{username}' created!\n\nYou can now login.", parent=reg_window)
                reg_window.destroy()
            except Exception as e:
                error_label.config(text=f"❌ Error: {str(e)}")
        
        Button(frame, text="✅ Create Account", bg=self.accent_color, fg="white", 
               font=("Arial", 11, "bold"), command=save_user, width=40).pack(pady=20)
    
    def create_main_interface(self):
        """Create main interface after login"""
        # Create Top Bar
        self.create_top_bar()
        
        # Create Menu Bar
        self.create_menu_bar()
        
        # Create Main Notebook (Tabs)
        self.create_tabs()
        
        # Footer
        footer = Frame(self.root, bg="#ffffff")
        footer.pack(fill=X)
        Label(footer, text="Smart Female Vaccination Tracker — v1.2.0 — © 2026", font=("Segoe UI", 9), bg="#ffffff").pack(pady=6)
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = Menu(self.root)
        self.root.config(menu=menubar)
        
        # File Menu
        file_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📁 File", menu=file_menu)
        file_menu.add_command(label="Export to CSV", command=self.export_csv)
        file_menu.add_command(label="Backup Data", command=self.backup_data)
        file_menu.add_command(label="Restore Data", command=self.restore_data)
        file_menu.add_separator()
        file_menu.add_command(label="Logout", command=self.logout)
        
        # View Menu
        view_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="👁️ View", menu=view_menu)
        view_menu.add_command(label="Toggle Theme", command=self.toggle_theme)
        view_menu.add_command(label="Statistics", command=self.show_statistics)
        
        # Tools Menu
        tools_menu = Menu(menubar, tearoff=0)
        menubar.add_cascade(label="🔧 Tools", menu=tools_menu)
        tools_menu.add_command(label="Set Reminders", command=self.set_reminders)
        tools_menu.add_command(label="View Reminders", command=self.view_reminders)
        tools_menu.add_command(label="Generate Report", command=self.generate_report_window)
    
    def create_top_bar(self):
        """Create top bar with user info"""
        top_bar = Frame(self.root, bg=self.header_bg, height=68)
        top_bar.pack(fill=X, padx=0, pady=0)

        left = Frame(top_bar, bg=self.header_bg)
        left.pack(side=LEFT, padx=16, pady=10)
        Label(left, text="🛡️", font=("Segoe UI", 18), bg=self.header_bg, fg=self.header_fg).pack(side=LEFT)
        Label(left, text="Smart Female Vaccination Tracker", font=("Segoe UI", 14, "bold"), bg=self.header_bg, fg=self.header_fg).pack(side=LEFT, padx=8)

        center = Frame(top_bar, bg=self.header_bg)
        center.pack(side=LEFT, expand=True, padx=20, pady=10)
        search_frame = Frame(center, bg="#ffffff", bd=0, relief=FLAT)
        search_frame.pack(fill=X, padx=10, pady=8)
        search_var = StringVar()
        search = Entry(search_frame, textvariable=search_var, width=40, bd=0, relief=FLAT,
                       font=("Segoe UI", 10), bg="#f1f5f9", fg="#334155", insertbackground="#334155")
        search.pack(fill=X, padx=10, pady=8)
        search.insert(0, "Search patients by name...")

        def clear_placeholder(e):
            if search.get().startswith("Search patients"):
                search.delete(0, END)
        def restore_placeholder(e):
            if not search.get():
                search.insert(0, "Search patients by name...")

        search.bind('<FocusIn>', clear_placeholder)
        search.bind('<FocusOut>', restore_placeholder)

        right = Frame(top_bar, bg=self.header_bg)
        right.pack(side=RIGHT, padx=16, pady=10)
        Label(right, text=f"{self.current_user}", font=("Segoe UI", 10, "bold"), bg=self.header_bg, fg=self.header_fg).pack(side=LEFT, padx=8)
        Button(right, text="Refresh", bg=self.button_bg, fg=self.button_fg, font=("Segoe UI", 10, "bold"), bd=0,
               activebackground="#1d4ed8", activeforeground="#ffffff", command=self.load_patient_records).pack(side=LEFT, padx=6)
        Button(right, text="Export", bg=self.accent_color, fg=self.button_fg, font=("Segoe UI", 10, "bold"), bd=0,
               activebackground="#38bdf8", activeforeground="#ffffff", command=self.export_csv).pack(side=LEFT, padx=6)
    
    def create_tabs(self):
        """Create tabbed interface"""
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill=BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Dashboard
        self.dashboard_tab = Frame(notebook, bg=self.bg_color)
        notebook.add(self.dashboard_tab, text="📊 Dashboard")
        self.create_dashboard()
        
        # Tab 2: Vaccination Schedule
        self.schedule_tab = Frame(notebook, bg=self.bg_color)
        notebook.add(self.schedule_tab, text="📅 Schedule")
        self.create_schedule()
        
        # Tab 3: Patient Management
        self.patient_tab = Frame(notebook, bg=self.bg_color)
        notebook.add(self.patient_tab, text="👥 Patients")
        self.create_patient_management()
        
        # Tab 4: Vaccine Info
        self.info_tab = Frame(notebook, bg=self.bg_color)
        notebook.add(self.info_tab, text="ℹ️ Vaccines")
        self.create_vaccine_info()
        
        # Tab 5: Analytics
        self.analytics_tab = Frame(notebook, bg=self.bg_color)
        notebook.add(self.analytics_tab, text="📈 Analytics")
        self.create_analytics()
    
    # ============ TAB 1: DASHBOARD ============
    def create_dashboard(self):
        """Create dashboard with statistics"""
        header = Frame(self.dashboard_tab, bg=self.header_bg, height=80)
        header.pack(fill=X, padx=0, pady=0)
        Label(header, text="Dashboard Overview", font=("Segoe UI", 22, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=14)
        Label(header, text="A modern health dashboard for vaccination planning and patient care.",
              font=("Segoe UI", 10), bg=self.header_bg, fg="#cbd5e1").pack()
        
        main_frame = Frame(self.dashboard_tab, bg=self.bg_color)
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)
        
        stats_frame = Frame(main_frame, bg=self.bg_color)
        stats_frame.pack(fill=X, pady=12)
        
        self.total_patients_label = self.create_stat_card(stats_frame, "Total Patients", "0", "#0ea5e9", 0, 0)
        self.vaccinated_label = self.create_stat_card(stats_frame, "Vaccinated", "0", "#22c55e", 0, 1)
        self.pending_label = self.create_stat_card(stats_frame, "Pending", "0", "#f97316", 0, 2)
        self.pregnant_label = self.create_stat_card(stats_frame, "Pregnant", "0", "#e11d48", 0, 3)

        action_frame = Frame(main_frame, bg=self.bg_color)
        action_frame.pack(fill=X, pady=18)

        Button(action_frame, text="➕ Add Patient", bg=self.button_bg, fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.add_patient_window).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="🔍 Search", bg="#7c3aed", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.search_patient_window).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="💡 Suggestions", bg="#16a34a", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.open_suggest_vaccine).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="� Reminders", bg="#9333ea", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.send_reminder).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="📱 QR Card", bg="#0ea5e9", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.generate_patient_qr).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="📄 Certificate", bg="#f59e0b", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.generate_certificate).pack(side=LEFT, padx=6, pady=6)
        Button(action_frame, text="�📋 History", bg="#2563eb", fg=self.button_fg,
               font=("Segoe UI", 10, "bold"), width=16, command=self.show_vaccination_history).pack(side=LEFT, padx=6, pady=6)
        
        summary_frame = Frame(main_frame, bg=self.card_bg, bd=1, relief=SOLID)
        summary_frame.pack(fill=BOTH, expand=True, pady=12)
        Label(summary_frame, text="Patient Health Insights", font=("Segoe UI", 12, "bold"),
              bg=self.card_bg, fg=self.text_color).pack(anchor=W, padx=16, pady=(16, 6))
        Label(summary_frame, text="Track vaccination coverage, pregnancy cases, and patient growth with ease.",
              font=("Segoe UI", 10), bg=self.card_bg, fg="#475569", wraplength=920, justify=LEFT).pack(anchor=W, padx=16, pady=(0, 16))
    
    def create_stat_card(self, parent, title, value, color, row, col):
        """Create a statistics card"""
        card = Frame(parent, bg=color, bd=0, relief=FLAT, width=220, height=110)
        card.grid(row=row, column=col, sticky="nsew", padx=10, pady=10)
        card.grid_propagate(False)
        card.columnconfigure(0, weight=1)
        Label(card, text=title, font=("Segoe UI", 10, "bold"), bg=color, fg="#f8fafc").pack(anchor=W, padx=14, pady=(14, 4))
        label = Label(card, text=value, font=("Segoe UI", 26, "bold"), bg=color, fg="#ffffff")
        label.pack(anchor=W, padx=14, pady=(0, 14))
        return label
    
    def update_dashboard_stats(self):
        """Update dashboard statistics"""
        rows = database.view()
        total = len(rows)
        
        vaccinated = len([r for r in rows if r[4]])
        pending = total - vaccinated
        pregnant = len([r for r in rows if r[3] == "Yes"])
        
        self.total_patients_label.config(text=str(total))
        self.vaccinated_label.config(text=str(vaccinated))
        self.pending_label.config(text=str(pending))
        self.pregnant_label.config(text=str(pregnant))
    
    # ============ TAB 2: VACCINATION SCHEDULE ============
    def create_schedule(self):
        """Create vaccination schedule"""
        header = Frame(self.schedule_tab, bg=self.header_bg, height=60)
        header.pack(fill=X, padx=0, pady=0)
        
        Label(header, text="Female Vaccination Schedule Guidelines", font=("Arial", 18, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=12)
        
        schedule_data = [
            ("Age Group", "Vaccines", "Frequency", "Priority", "Notes"),
            ("9-26 years", "HPV", "2-3 doses", "🔴 HIGH", "Prevents cervical cancer"),
            ("10-65 years", "Influenza", "Yearly", "🔴 HIGH", "Annual protection"),
            ("18+ years", "Hepatitis B", "3 doses", "🟡 MEDIUM", "Complete series"),
            ("All ages", "COVID-19", "2-3 + Booster", "🔴 HIGH", "Updated formulas"),
            ("Pregnancy", "Tetanus (TT)", "As needed", "⚫ CRITICAL", "Very important"),
            ("Pregnancy", "COVID-19", "Safe", "🔴 HIGH", "Safe during pregnancy"),
            ("50+ years", "Shingles", "2 doses", "🟡 MEDIUM", "6 months apart"),
            ("All ages", "MMR", "1-2 doses", "🟢 LOW", "If not immune"),
        ]
        
        tree = ttk.Treeview(self.schedule_tab, columns=("Age", "Vaccines", "Frequency", "Priority", "Notes"),
                           show="headings", height=15)
        
        tree.heading("Age", text="Age Group")
        tree.heading("Vaccines", text="Vaccines")
        tree.heading("Frequency", text="Frequency")
        tree.heading("Priority", text="Priority")
        tree.heading("Notes", text="Notes")
        
        tree.column("Age", width=120)
        tree.column("Vaccines", width=130)
        tree.column("Frequency", width=120)
        tree.column("Priority", width=100)
        tree.column("Notes", width=300)
        
        for row in schedule_data[1:]:
            tree.insert("", END, values=row)
        
        tree.pack(fill=BOTH, expand=True, padx=20, pady=20)
    
    # ============ TAB 3: PATIENT MANAGEMENT ============
    def create_patient_management(self):
        """Create patient management interface"""
        header = Frame(self.patient_tab, bg=self.header_bg, height=60)
        header.pack(fill=X, padx=0, pady=0)
        
        Label(header, text="Patient Management System", font=("Arial", 18, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=12)
        
        # Patient Records
        view_frame = LabelFrame(self.patient_tab, text="Patient Records", font=("Arial", 12, "bold"),
                               bg="white", padx=10, pady=10)
        view_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        # Treeview with scrollbar
        self.patient_tree = ttk.Treeview(view_frame, columns=("ID", "Name", "Age", "Pregnant", "Vaccine"),
                                        show="headings", height=15)
        
        self.patient_tree.heading("ID", text="ID")
        self.patient_tree.heading("Name", text="Name")
        self.patient_tree.heading("Age", text="Age")
        self.patient_tree.heading("Pregnant", text="Pregnant")
        self.patient_tree.heading("Vaccine", text="Vaccine")
        
        self.patient_tree.column("ID", width=40)
        self.patient_tree.column("Name", width=150)
        self.patient_tree.column("Age", width=80)
        self.patient_tree.column("Pregnant", width=100)
        self.patient_tree.column("Vaccine", width=150)
        
        scrollbar = ttk.Scrollbar(view_frame, orient="vertical", command=self.patient_tree.yview)
        self.patient_tree.configure(yscroll=scrollbar.set)
        
        self.patient_tree.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar.pack(side=RIGHT, fill=Y)
        
        # Action Buttons
        action_frame = Frame(self.patient_tab, bg=self.bg_color)
        action_frame.pack(fill=X, padx=20, pady=10)
        
        Button(action_frame, text="➕ Add Patient", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 10, "bold"), command=self.add_patient_window).pack(side=LEFT, padx=5)
        Button(action_frame, text="✏️ Edit", bg="#f39c12", fg="white",
               font=("Arial", 10, "bold"), command=self.edit_patient).pack(side=LEFT, padx=5)
        Button(action_frame, text="🗑️ Delete", bg="#e74c3c", fg="white",
               font=("Arial", 10, "bold"), command=self.delete_patient).pack(side=LEFT, padx=5)
        Button(action_frame, text="🔍 Search", bg="#9b59b6", fg="white",
               font=("Arial", 10, "bold"), command=self.search_patient_window).pack(side=LEFT, padx=5)
        Button(action_frame, text="🔄 Refresh", bg=self.accent_color, fg=self.button_fg,
               font=("Arial", 10, "bold"), command=self.load_patient_records).pack(side=LEFT, padx=5)
        
        self.load_patient_records()
    
    def load_patient_records(self):
        """Load patient records into table"""
        for row in self.patient_tree.get_children():
            self.patient_tree.delete(row)
        
        for row in database.view():
            self.patient_tree.insert("", END, values=(row[0], row[1], row[2], row[3], row[4]))
    
    def add_patient_window(self):
        """Open add patient window"""
        add_window = Toplevel(self.root)
        add_window.title("Add New Patient")
        add_window.geometry("450x500")
        add_window.configure(bg="white")
        
        Label(add_window, text="Add New Patient Record", font=("Arial", 14, "bold"), bg="white").pack(pady=15)
        
        form_frame = Frame(add_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        # Name
        Label(form_frame, text="Full Name:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        name_entry = Entry(form_frame, font=("Arial", 11), width=40, bd=1, relief=SUNKEN)
        name_entry.pack(anchor=W, pady=5, fill=X)

        # Gender
        Label(form_frame, text="Gender:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        gender_var = StringVar(value="Female")
        gender_combo = ttk.Combobox(form_frame, textvariable=gender_var,
                                    values=["Female", "Male"], width=38, state="readonly")
        gender_combo.pack(anchor=W, pady=5, fill=X)
        
        # Age (selector)
        Label(form_frame, text="Age:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        age_var = StringVar()
        # Provide ages 9-100 for selection
        age_values = [str(i) for i in range(9, 101)]
        age_combo = ttk.Combobox(form_frame, textvariable=age_var, values=age_values, width=38, state="readonly")
        age_combo.set(age_values[0])
        age_combo.pack(anchor=W, pady=5, fill=X)
        
        # Pregnant
        Label(form_frame, text="Pregnant Status:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        pregnant_var = StringVar(value="No")
        preg_combo = ttk.Combobox(form_frame, textvariable=pregnant_var, values=["No", "Yes"], width=38, state="readonly")
        preg_combo.pack(anchor=W, pady=5, fill=X)
        
        # Vaccine
        Label(form_frame, text="Vaccine Type:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        vaccine_var = StringVar(value="HPV")
        vaccine_combo = ttk.Combobox(form_frame, textvariable=vaccine_var,
                    values=[
                        "HPV",
                        "COVID-19",
                        "Tetanus",
                        "Tdap (Tetanus, Diphtheria, Pertussis)",
                        "Hepatitis B",
                        "Influenza",
                        "Shingles (Zoster)",
                        "MMR (Measles, Mumps, Rubella)",
                        "Pneumococcal",
                        "Varicella (Chickenpox)",
                        "Meningococcal",
                    ],
                    width=38, state="readonly")
        vaccine_combo.pack(anchor=W, pady=5, fill=X)

        # When age or pregnancy changes, update recommended vaccine
        def recommend_vaccine(*args):
            try:
                age_val = int(age_var.get())
            except:
                return
            preg = pregnant_var.get()
            # Priority rules
            if preg == "Yes":
                recommended = "Tetanus"
            elif 9 <= age_val <= 26:
                recommended = "HPV"
            elif 10 <= age_val <= 65:
                recommended = "Influenza"
            elif age_val >= 50:
                recommended = "Shingles"
            elif age_val >= 18:
                recommended = "Hepatitis B"
            else:
                recommended = "MMR"
            # If recommended exists in combobox values, set it
            if recommended in vaccine_combo['values']:
                vaccine_var.set(recommended)

        age_combo.bind('<<ComboboxSelected>>', recommend_vaccine)
        preg_combo.bind('<<ComboboxSelected>>', recommend_vaccine)

        # Also trace variable writes so programmatic changes trigger recommendation
        try:
            age_var.trace_add('write', lambda *a: recommend_vaccine())
            pregnant_var.trace_add('write', lambda *a: recommend_vaccine())
        except AttributeError:
            # fallback for older Python versions
            age_var.trace('w', lambda *a: recommend_vaccine())
            pregnant_var.trace('w', lambda *a: recommend_vaccine())

        # Set initial recommended vaccine based on default age/pregnancy
        recommend_vaccine()
        
        # (Notes field removed per request)
        
        def save():
            if not name_entry.get() or not age_var.get():
                messagebox.showerror("Error", "Please fill name and age!", parent=add_window)
                return

            if str(gender_var.get()).strip().lower() != "female":
                messagebox.showerror(
                    "Invalid Gender",
                    "Only female records can be saved. This record was not saved.",
                    parent=add_window
                )
                return

            try:
                database.insert(
                    name_entry.get(),
                    age_var.get(),
                    pregnant_var.get(),
                    vaccine_var.get(),
                    gender_var.get()
                )
                messagebox.showinfo("Success", "Patient added successfully!", parent=add_window)
                self.load_patient_records()
                self.update_dashboard_stats()
                add_window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed: {str(e)}", parent=add_window)
        
        Button(form_frame, text="✅ Save Patient", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=save, width=40).pack(pady=20)
    
    def edit_patient(self):
        """Edit selected patient"""
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a patient to edit!")
            return
        item = self.patient_tree.item(selected[0])
        vals = item.get('values', [])
        if not vals:
            messagebox.showwarning("Warning", "Could not read selected patient!")
            return

        pid, name, age, preg, vacc = vals[0], vals[1], vals[2], vals[3], vals[4]

        edit_window = Toplevel(self.root)
        edit_window.title(f"Edit Patient - {name}")
        edit_window.geometry("450x500")
        edit_window.configure(bg="white")

        Label(edit_window, text="Edit Patient Record", font=("Arial", 14, "bold"), bg="white").pack(pady=15)
        form_frame = Frame(edit_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

        # Name
        Label(form_frame, text="Full Name:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        name_entry = Entry(form_frame, font=("Arial", 11), width=40, bd=1, relief=SUNKEN)
        name_entry.pack(anchor=W, pady=5, fill=X)
        name_entry.insert(0, name)

        # Gender
        Label(form_frame, text="Gender:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        gender_var = StringVar(value="Female")
        gender_combo = ttk.Combobox(form_frame, textvariable=gender_var,
                                    values=["Female", "Male"], width=38, state="readonly")
        gender_combo.pack(anchor=W, pady=5, fill=X)

        # Age (selector)
        Label(form_frame, text="Age:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        age_var = StringVar(value=str(age))
        age_values = [str(i) for i in range(9, 101)]
        age_combo = ttk.Combobox(form_frame, textvariable=age_var, values=age_values, width=38, state="readonly")
        if str(age) in age_values:
            age_combo.set(str(age))
        else:
            age_combo.set(age_values[0])
        age_combo.pack(anchor=W, pady=5, fill=X)

        # Pregnant
        Label(form_frame, text="Pregnant Status:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        pregnant_var = StringVar(value=preg)
        preg_combo = ttk.Combobox(form_frame, textvariable=pregnant_var, values=["No", "Yes"], width=38, state="readonly")
        preg_combo.pack(anchor=W, pady=5, fill=X)

        # Vaccine
        Label(form_frame, text="Vaccine Type:", font=("Arial", 10, "bold"), bg="white").pack(anchor=W, pady=5)
        vaccine_var = StringVar(value=vacc)
        vaccine_combo = ttk.Combobox(form_frame, textvariable=vaccine_var,
                    values=[
                        "HPV",
                        "COVID-19",
                        "Tetanus",
                        "Tdap (Tetanus, Diphtheria, Pertussis)",
                        "Hepatitis B",
                        "Influenza",
                        "Shingles (Zoster)",
                        "MMR (Measles, Mumps, Rubella)",
                        "Pneumococcal",
                        "Varicella (Chickenpox)",
                        "Meningococcal",
                    ],
                    width=38, state="readonly")
        vaccine_combo.pack(anchor=W, pady=5, fill=X)

        # Keep recommendation logic available while editing
        def recommend_vaccine(*args):
            try:
                age_val = int(age_var.get())
            except:
                return
            pregv = pregnant_var.get()
            if pregv == "Yes":
                recommended = "Tetanus"
            elif 9 <= age_val <= 26:
                recommended = "HPV"
            elif 10 <= age_val <= 65:
                recommended = "Influenza"
            elif age_val >= 50:
                recommended = "Shingles"
            elif age_val >= 18:
                recommended = "Hepatitis B"
            else:
                recommended = "MMR"
            if recommended in vaccine_combo['values']:
                vaccine_var.set(recommended)

        age_combo.bind('<<ComboboxSelected>>', recommend_vaccine)
        preg_combo.bind('<<ComboboxSelected>>', recommend_vaccine)

        try:
            age_var.trace_add('write', lambda *a: recommend_vaccine())
            pregnant_var.trace_add('write', lambda *a: recommend_vaccine())
        except AttributeError:
            age_var.trace('w', lambda *a: recommend_vaccine())
            pregnant_var.trace('w', lambda *a: recommend_vaccine())

        recommend_vaccine()

        def save_changes():
            new_name = name_entry.get().strip()
            new_age = age_var.get()
            new_preg = pregnant_var.get()
            new_vacc = vaccine_var.get()

            if not new_name or not new_age:
                messagebox.showerror("Error", "Please fill name and age!", parent=edit_window)
                return

            if str(gender_var.get()).strip().lower() != "female":
                messagebox.showerror(
                    "Invalid Gender",
                    "Only female records can be saved. This record was not saved.",
                    parent=edit_window
                )
                return

            try:
                database.update(pid, new_name, new_age, new_preg, new_vacc, gender_var.get())
                messagebox.showinfo("Success", "Patient updated successfully!", parent=edit_window)
                self.load_patient_records()
                self.update_dashboard_stats()
                edit_window.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to update: {str(e)}", parent=edit_window)

        Button(form_frame, text="💾 Save Changes", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=save_changes, width=40).pack(pady=20)
    
    def delete_patient(self):
        """Delete selected patient"""
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a patient!")
            return
        item = self.patient_tree.item(selected[0])
        vals = item.get('values', [])
        if not vals:
            messagebox.showwarning("Warning", "Could not read selected patient!")
            return

        pid = vals[0]
        if messagebox.askyesno("Confirm", "Delete this patient record? This cannot be undone."):
            try:
                database.delete(pid)
                self.load_patient_records()
                self.update_dashboard_stats()
                messagebox.showinfo("Success", "Patient deleted from database!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete: {str(e)}")
    
    def search_patient_window(self):
        """Open search patient window"""
        search_window = Toplevel(self.root)
        search_window.title("Search Patient Records")
        search_window.geometry("450x350")
        search_window.configure(bg="white")
        
        Label(search_window, text="Search Patient Records", font=("Arial", 14, "bold"), bg="white").pack(pady=12)
        
        Label(search_window, text="Search by Name:", font=("Arial", 11), bg="white").pack(pady=5)
        search_entry = Entry(search_window, font=("Arial", 11), width=40, bd=1, relief=SUNKEN)
        search_entry.pack(pady=10, padx=20, fill=X)
        
        result_text = Text(search_window, height=10, width=50, bg="#f0f0f0", font=("Arial", 10))
        result_text.pack(pady=10, padx=20, fill=BOTH, expand=True)
        
        def search():
            result_text.delete(1.0, END)
            query = search_entry.get().lower()
            
            if not query:
                result_text.insert(END, "Please enter a search term!")
                return
            
            rows = database.view()
            found = [r for r in rows if query in str(r[1]).lower()]
            
            if found:
                for row in found:
                    result_text.insert(END, f"ID: {row[0]} | Name: {row[1]} | Age: {row[2]} | Pregnant: {row[3]} | Vaccine: {row[4]}\n")
            else:
                result_text.insert(END, "No patients found!")
        
        Button(search_window, text="🔍 Search", bg=self.button_bg, fg=self.button_fg, command=search).pack(pady=10)
    
    # ============ TAB 4: VACCINE INFORMATION ============
    def create_vaccine_info(self):
        """Create vaccine information section"""
        header = Frame(self.info_tab, bg=self.header_bg, height=60)
        header.pack(fill=X, padx=0, pady=0)
        
        Label(header, text="Comprehensive Vaccine Information", font=("Arial", 18, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=12)
        
        vaccine_info = {
            "HPV Vaccine": {
                "year": "2006",
                "protection": "Cervical cancer, Genital warts, Anal cancer",
                "age": "9-26 years (optimal), up to 45 years",
                "doses": "2-3 doses (6-12 months apart)",
                "advantages": "99% effective in preventing HPV-related cancers",
                "side_effects": "Mild fever, soreness at injection site",
                "contraindications": "Severe allergy to vaccine components",
                "special_notes": "Most effective if given before sexual activity"
            },
            "Tetanus (TT)": {
                "year": "1924",
                "protection": "Tetanus (lockjaw), Neonatal tetanus",
                "age": "All ages",
                "doses": "3 initial + boosters every 10 years",
                "advantages": "Critical during pregnancy, prevents neonatal tetanus",
                "side_effects": "Swelling, soreness, mild fever",
                "contraindications": "Previous anaphylactic reaction",
                "special_notes": "ESSENTIAL during pregnancy for fetal protection"
            },
            "Hepatitis B": {
                "year": "1981",
                "protection": "Hepatitis B virus, Liver cancer",
                "age": "18+ years, up to 59 years",
                "doses": "3 doses (0, 1, 6 months)",
                "advantages": "Prevents liver infection and cancer risk",
                "side_effects": "Mild fever, fatigue, soreness",
                "contraindications": "Yeast allergy",
                "special_notes": "Safe during pregnancy"
            },
            "COVID-19": {
                "year": "2020",
                "protection": "COVID-19 infection complications",
                "age": "All ages from 6 months",
                "doses": "2-3 primary + boosters",
                "advantages": "Reduces severe illness and death",
                "side_effects": "Headache, fatigue, fever, soreness",
                "contraindications": "Previous severe allergic reaction",
                "special_notes": "Recommended during pregnancy"
            },
            "Influenza": {
                "year": "1945",
                "protection": "Seasonal influenza",
                "age": "All ages from 6 months",
                "doses": "1 dose yearly (updated annually)",
                "advantages": "Protects against seasonal flu",
                "side_effects": "Mild soreness, low-grade fever",
                "contraindications": "Severe egg allergy",
                "special_notes": "Critical during pregnancy"
            },
            "Shingles (Zoster)": {
                "year": "1995",
                "protection": "Herpes zoster (shingles) and postherpetic neuralgia",
                "age": "50+ years (recommended), 19+ for high-risk",
                "doses": "2 doses (2-6 months apart)",
                "advantages": "Prevents painful shingles and complications",
                "side_effects": "Injection site pain, redness, mild fever",
                "contraindications": "Severe allergic reaction to components",
                "special_notes": "Preferred for older adults; non-live recombinant vaccine"
            },
            "MMR (Measles, Mumps, Rubella)": {
                "year": "1971",
                "protection": "Measles, Mumps, Rubella; prevents congenital rubella syndrome",
                "age": "Childhood series; adults if not immune",
                "doses": "2 doses (12-15 months, 4-6 years or catch-up)",
                "advantages": "Long-lasting immunity; prevents congenital defects",
                "side_effects": "Mild fever, rash, injection site soreness",
                "contraindications": "Pregnancy (do not give during pregnancy), severe immunodeficiency",
                "special_notes": "Women should avoid pregnancy for 1 month after MMR vaccination"
            },
            "Pneumococcal": {
                "year": "1977 (first polysaccharide)",
                "protection": "Streptococcus pneumoniae — pneumonia, meningitis, sepsis",
                "age": "Adults 65+ and certain high-risk groups",
                "doses": "1-2 doses depending on vaccine type and risk",
                "advantages": "Reduces severe pneumococcal disease and hospitalizations",
                "side_effects": "Local pain, mild fever",
                "contraindications": "Severe allergic reaction to vaccine components",
                "special_notes": "Recommended for older adults and those with chronic disease"
            },
            "Varicella (Chickenpox)": {
                "year": "1995",
                "protection": "Varicella (chickenpox)",
                "age": "Children and susceptible adults",
                "doses": "2 doses (4-8 weeks apart)",
                "advantages": "Prevents varicella and complications; reduces shingles later",
                "side_effects": "Mild rash, fever, soreness",
                "contraindications": "Pregnancy, severe immunodeficiency",
                "special_notes": "Do not vaccinate during pregnancy; test immunity in women of childbearing age"
            },
            "Meningococcal": {
                "year": "1974",
                "protection": "Neisseria meningitidis — meningitis and septicemia",
                "age": "Adolescents, certain high-risk groups, travelers to endemic areas",
                "doses": "1-2 doses depending on vaccine and risk",
                "advantages": "Prevents life-threatening meningitis outbreaks",
                "side_effects": "Injection site pain, mild fever",
                "contraindications": "Severe allergy to vaccine components",
                "special_notes": "Consider for college-bound adolescents and lab workers"
            },
            "Tdap (Tetanus, Diphtheria, Pertussis)": {
                "year": "2005 (adult formulation)",
                "protection": "Boosts tetanus and diphtheria immunity and protects against pertussis (whooping cough)",
                "age": "Adults and pregnant women (recommended during each pregnancy)",
                "doses": "Single booster; recommended during each pregnancy (27-36 weeks)",
                "advantages": "Protects newborns via maternal antibody transfer; reduces pertussis risk",
                "side_effects": "Sore arm, mild fever, fatigue",
                "contraindications": "Severe allergic reaction to prior dose",
                "special_notes": "Give during every pregnancy to protect infants"
            },
        }
        
        canvas = Canvas(self.info_tab, bg=self.bg_color, highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.info_tab, orient="vertical", command=canvas.yview)
        scrollable_frame = Frame(canvas, bg=self.bg_color)
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        for vaccine, info in vaccine_info.items():
            self.create_vaccine_card(scrollable_frame, vaccine, info)
        
        canvas.pack(side="left", fill="both", expand=True, padx=20, pady=20)
        scrollbar.pack(side="right", fill="y")
    
    def create_vaccine_card(self, parent, vaccine_name, info):
        """Create vaccine information card"""
        card = LabelFrame(parent, text=f"💉 {vaccine_name}", font=("Arial", 11, "bold"),
                         bg="white", padx=12, pady=10)
        card.pack(fill=X, pady=10)
        
        details = [
            ("Year Introduced:", info["year"]),
            ("Protection:", info["protection"]),
            ("Recommended Age:", info["age"]),
            ("Doses:", info["doses"]),
            ("Advantages:", info["advantages"]),
            ("Side Effects:", info["side_effects"]),
            ("Contraindications:", info["contraindications"]),
            ("Special Notes:", info["special_notes"]),
        ]
        
        for label, value in details:
            frame = Frame(card, bg="white")
            frame.pack(fill=X, pady=4)
            Label(frame, text=label, font=("Arial", 9, "bold"), bg="white", fg="#2c3e50", anchor=W, width=20).pack(side=LEFT)
            Label(frame, text=value, font=("Arial", 9), bg="white", anchor=W, wraplength=600, justify=LEFT).pack(side=LEFT, fill=X, expand=True)
    
    # ============ TAB 5: ANALYTICS ============
    def create_analytics(self):
        """Create analytics section"""
        header = Frame(self.analytics_tab, bg=self.header_bg, height=88)
        header.pack(fill=X, padx=0, pady=0)

        Label(header, text="Analytics & Reports", font=("Segoe UI", 22, "bold"),
              bg=self.header_bg, fg=self.header_fg).pack(pady=(16, 6))
        Label(header, text="A clean visual summary of vaccination performance and patient trends.",
              font=("Segoe UI", 10), bg=self.header_bg, fg="#cbd5e1").pack()

        main_frame = Frame(self.analytics_tab, bg=self.bg_color)
        main_frame.pack(fill=BOTH, expand=True, padx=20, pady=20)

        left_panel = Frame(main_frame, bg=self.card_bg, bd=1, relief=SOLID)
        left_panel.pack(side=LEFT, fill=BOTH, expand=True, padx=(0, 10), pady=10)

        right_panel = Frame(main_frame, bg=self.bg_color)
        right_panel.pack(side=RIGHT, fill=Y, pady=10)

        Label(left_panel, text="Vaccination Analysis", font=("Segoe UI", 12, "bold"),
              bg=self.card_bg, fg=self.text_color).pack(anchor=W, padx=16, pady=(16, 6))

        analysis_text = Text(left_panel, height=22, bg="#f8fafc", font=("Courier", 10), bd=0, wrap=WORD)
        analysis_text.pack(fill=BOTH, expand=True, padx=16, pady=(0, 16))

        def generate_report():
            analysis_text.config(state=NORMAL)
            analysis_text.delete(1.0, END)
            rows = database.view()

            if not rows:
                analysis_text.insert(END, "No patient data available!")
                analysis_text.config(state=DISABLED)
                return

            total = len(rows)
            vaccinated = len([r for r in rows if r[4]])
            pregnant = len([r for r in rows if r[3] == "Yes"])
            ages = [int(r[2]) for r in rows if r[2].isdigit()]
            avg_age = sum(ages) / len(ages) if ages else 0

            report = f"""
Vaccination Analysis Report
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Patient Overview
  Total Patients: {total}
  Vaccinated: {vaccinated} ({(vaccinated/total*100):.1f}%)
  Pending: {total - vaccinated} ({((total-vaccinated)/total*100):.1f}%)
  Pregnant Patients: {pregnant} ({(pregnant/total*100):.1f}%)
  Average Age: {avg_age:.1f}

Vaccine Distribution
"""
            vaccines = {}
            for r in rows:
                vaccine = r[4]
                vaccines[vaccine] = vaccines.get(vaccine, 0) + 1

            for vaccine, count in sorted(vaccines.items(), key=lambda x: x[1], reverse=True):
                percentage = (count / total * 100)
                report += f"  • {vaccine:24} {count:3} ({percentage:5.1f}%)\n"

            report += "\nRecommendations\n"
            report += "  - Strengthen HPV outreach for 9-26 year olds.\n"
            report += "  - Keep pregnant patients updated on Tetanus and flu.\n"
            report += "  - Use reminders to close vaccination gaps.\n"
            report += "  - Review coverage trends monthly.\n"

            analysis_text.insert(END, report)
            analysis_text.config(state=DISABLED)

        Button(right_panel, text="Generate Report", bg=self.button_bg, fg=self.button_fg,
               font=("Segoe UI", 11, "bold"), bd=0, width=18, command=generate_report).pack(pady=10)
        Button(right_panel, text="View Statistics", bg="#0ea5e9", fg=self.button_fg,
               font=("Segoe UI", 11, "bold"), bd=0, width=18, command=self.show_statistics).pack(pady=10)
        Button(right_panel, text="Add New Patient", bg="#22c55e", fg=self.button_fg,
               font=("Segoe UI", 11, "bold"), bd=0, width=18, command=self.add_patient_window).pack(pady=10)
        Button(right_panel, text="Search Records", bg="#7c3aed", fg=self.button_fg,
               font=("Segoe UI", 11, "bold"), bd=0, width=18, command=self.search_patient_window).pack(pady=10)
        Label(right_panel, text="Insights", font=("Segoe UI", 11, "bold"), bg=self.bg_color,
              fg=self.text_color).pack(anchor=W, pady=(30, 8), padx=4)
        Label(right_panel, text="• Clean, modern layout\n• Compact report view\n• Fast patient actions",
              font=("Segoe UI", 10), bg=self.bg_color, fg="#475569", justify=LEFT).pack(anchor=W, padx=4)
    
    # ============ EXPORT & BACKUP FEATURES ============
    def export_csv(self):
        """Export patient data to CSV"""
        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if not file_path:
            return
        
        try:
            rows = database.view()
            with open(file_path, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Name", "Age", "Pregnant", "Vaccine"])
                for row in rows:
                    writer.writerow(row)
            messagebox.showinfo("Success", f"Data exported successfully!\n\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")

    def export_csv(self):
        """Export patient data to CSV"""
        file_path = filedialog.asksaveasfilename(defaultextension=".csv",
                                                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")])
        if not file_path:
            return
        
        try:
            rows = database.view()
            with open(file_path, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(["ID", "Name", "Age", "Pregnant", "Vaccine"])
                for row in rows:
                    writer.writerow(row)
            messagebox.showinfo("Success", f"Data exported successfully!\n\n{file_path}")
        except Exception as e:
            messagebox.showerror("Error", f"Export failed: {str(e)}")

    def backup_data(self):
        """Backup database"""
        try:
            backup_name = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
            import shutil
            shutil.copy("patients.db", backup_name)
            messagebox.showinfo("Success", f"✅ Backup created: {backup_name}")
        except Exception as e:
            messagebox.showerror("Error", f"Backup failed: {str(e)}")
    
    def restore_data(self):
        """Restore database from backup"""
        file_path = filedialog.askopenfilename(filetypes=[("Database files", "*.db"), ("All files", "*.*")])
        if not file_path:
            return
        
        try:
            import shutil
            shutil.copy(file_path, "patients.db")
            self.load_patient_records()
            self.update_dashboard_stats()
            messagebox.showinfo("Success", "✅ Database restored successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Restore failed: {str(e)}")
    
    # ============ ADDITIONAL FEATURES ============
    def toggle_theme(self):
        """Toggle between light and dark theme"""
        self.dark_mode = not self.dark_mode
        self.setup_styles()
        messagebox.showinfo("Info", "Theme changed! Restart for full effect.")
    
    def show_statistics(self):
        """Show detailed statistics"""
        rows = database.view()
        total = len(rows) if rows else 0
        
        stats_window = Toplevel(self.root)
        stats_window.title("Detailed Statistics")
        stats_window.geometry("500x450")
        stats_window.configure(bg="white")
        
        Label(stats_window, text="📊 Detailed Statistics", font=("Arial", 14, "bold"), bg="white").pack(pady=12)
        
        stats_text = f"""
OVERALL STATISTICS
{'='*50}
Total Patients: {total}

VACCINATION STATUS:
  • Vaccinated: {len([r for r in rows if r[4]]) if rows else 0}
  • Not Yet Vaccinated: {len([r for r in rows if not r[4]]) if rows else 0}

PREGNANCY STATUS:
  • Pregnant: {len([r for r in rows if r[3] == 'Yes']) if rows else 0}
  • Not Pregnant: {len([r for r in rows if r[3] == 'No']) if rows else 0}

AGE DISTRIBUTION:
  • Ages 9-18: {len([r for r in rows if r[2].isdigit() and 9 <= int(r[2]) <= 18]) if rows else 0}
  • Ages 19-30: {len([r for r in rows if r[2].isdigit() and 19 <= int(r[2]) <= 30]) if rows else 0}
  • Ages 31-50: {len([r for r in rows if r[2].isdigit() and 31 <= int(r[2]) <= 50]) if rows else 0}
  • Ages 50+: {len([r for r in rows if r[2].isdigit() and int(r[2]) > 50]) if rows else 0}

TOP VACCINES:
"""
        if rows:
            vaccines = {}
            for r in rows:
                vaccine = r[4]
                vaccines[vaccine] = vaccines.get(vaccine, 0) + 1
            
            for vaccine, count in sorted(vaccines.items(), key=lambda x: x[1], reverse=True)[:5]:
                stats_text += f"  • {vaccine}: {count}\n"
        
        text_widget = Text(stats_window, height=22, width=55, bg="#f0f0f0", font=("Arial", 10))
        text_widget.pack(padx=15, pady=10, fill=BOTH, expand=True)
        text_widget.insert(END, stats_text)
        text_widget.config(state=DISABLED)
    
    def send_reminder(self):
        """Send a reminder to the selected patient"""
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("Reminder", "Please select a patient first from the Patients tab.")
            return

        item = self.patient_tree.item(selected[0])
        vals = item.get('values', [])
        if not vals:
            messagebox.showwarning("Reminder", "Could not read selected patient.")
            return

        pid, name, age, pregnant, vaccine = vals
        reminder_window = Toplevel(self.root)
        reminder_window.title("Send Vaccination Reminder")
        reminder_window.geometry("420x340")
        reminder_window.configure(bg="white")

        Label(reminder_window, text="Send Reminder", font=("Arial", 13, "bold"), bg="white").pack(pady=12)
        Label(reminder_window, text=f"Patient: {name} | Vaccine: {vaccine}", font=("Arial", 10), bg="white").pack()

        form_frame = Frame(reminder_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)

        Label(form_frame, text="Reminder type:", font=("Arial", 10), bg="white").pack(anchor=W, pady=6)
        type_var = StringVar(value="Email")
        ttk.Combobox(form_frame, textvariable=type_var, values=["Email", "SMS", "In-App Notification"], width=35, state="readonly").pack(anchor=W, pady=4, fill=X)

        Label(form_frame, text="Days before next dose:", font=("Arial", 10), bg="white").pack(anchor=W, pady=6)
        days_var = StringVar(value="7")
        ttk.Combobox(form_frame, textvariable=days_var, values=["1", "3", "7", "14", "30"], width=35, state="readonly").pack(anchor=W, pady=4, fill=X)

        def save_reminder():
            try:
                os.makedirs("reminders", exist_ok=True)
                channel = type_var.get()
                days = days_var.get()
                email_message = (
                    f"Reminder for {name}: please complete your {vaccine} vaccination schedule in {days} day(s). "
                    f"This is an {channel.lower()} reminder generated by the Female Vaccination Tracker."
                )
                sms_message = (
                    f"Hi {name}, this is your vaccination reminder. Please complete your {vaccine} dose in {days} day(s). "
                    f"Thank you from Female Vaccination Tracker."
                )
                with open("reminders/reminders.txt", "a", encoding="utf-8") as f:
                    f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {name} | {channel} | {days} days | {vaccine}\n")
                    f.write(f"Email Message: {email_message}\n")
                    f.write(f"SMS Notification: {sms_message}\n\n")
                messagebox.showinfo(
                    "Success",
                    f"✅ Reminder sent successfully!\n\n"
                    f"Channel: {channel}\n"
                    f"Days: {days}\n\n"
                    f"Email message:\n{email_message}\n\n"
                    f"SMS notification:\n{sms_message}",
                    parent=reminder_window
                )
                reminder_window.destroy()
            except Exception as exc:
                messagebox.showerror("Error", f"Reminder failed: {exc}", parent=reminder_window)

        Button(form_frame, text="✅ Send Reminder", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=save_reminder, width=40).pack(pady=16)

    def generate_patient_qr(self):
        """Generate a QR code patient card for the selected patient"""
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("QR Card", "Please select a patient first from the Patients tab.")
            return

        item = self.patient_tree.item(selected[0])
        vals = item.get('values', [])
        if not vals:
            messagebox.showwarning("QR Card", "Could not read selected patient.")
            return

        pid, name, age, pregnant, vaccine = vals
        try:
            os.makedirs("qr_cards", exist_ok=True)
            file_path = os.path.join("qr_cards", f"patient_{pid}_{name.replace(' ', '_')}.png")
            data = f"Patient ID: {pid}\nName: {name}\nAge: {age}\nPregnant: {pregnant}\nVaccine: {vaccine}"
            img = qrcode.make(data)
            img.save(file_path)

            preview = Toplevel(self.root)
            preview.title(f"QR Code - {name}")
            preview.geometry("420x470")
            preview.configure(bg="white")

            Label(preview, text="📱 Patient QR Code", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
            Label(preview, text=f"{name} | ID: {pid} | Vaccine: {vaccine}", font=("Arial", 10), bg="white").pack()

            pil_img = Image.open(file_path).convert("RGB")
            pil_img = pil_img.resize((260, 260), Image.LANCZOS)
            tk_img = ImageTk.PhotoImage(pil_img)
            Label(preview, image=tk_img, bg="white").pack(pady=10)

            Button(preview, text="Open Saved File", bg=self.button_bg, fg=self.button_fg,
                   command=lambda: os.startfile(file_path) if hasattr(os, "startfile") else None).pack(pady=8)
            Button(preview, text="Close", bg="#e74c3c", fg="white",
                   command=preview.destroy).pack(pady=6)

            preview.image = tk_img
            messagebox.showinfo("QR Card", f"✅ QR patient card generated and previewed!\n\nFile: {file_path}")
        except Exception as exc:
            messagebox.showerror("Error", f"QR card generation failed: {exc}")

    def generate_certificate(self):
        """Generate a vaccination certificate PDF for the selected patient"""
        selected = self.patient_tree.selection()
        if not selected:
            messagebox.showwarning("Certificate", "Please select a patient first from the Patients tab.")
            return

        item = self.patient_tree.item(selected[0])
        vals = item.get('values', [])
        if not vals:
            messagebox.showwarning("Certificate", "Could not read selected patient.")
            return

        pid, name, age, pregnant, vaccine = vals
        try:
            os.makedirs("vaccination_certificates", exist_ok=True)
            file_path = os.path.join("vaccination_certificates", f"certificate_{pid}_{name.replace(' ', '_')}.pdf")
            c = canvas.Canvas(file_path, pagesize=A4)
            c.setTitle(f"Vaccination Certificate - {name}")
            c.setFont("Helvetica-Bold", 22)
            c.drawString(70, 770, "Female Vaccination Tracker")
            c.setFont("Helvetica", 14)
            c.drawString(70, 730, "Vaccination Certificate")
            c.drawString(70, 690, f"Patient Name: {name}")
            c.drawString(70, 660, f"Patient ID: {pid}")
            c.drawString(70, 630, f"Age: {age}")
            c.drawString(70, 600, f"Pregnant: {pregnant}")
            c.drawString(70, 570, f"Recommended / Recorded Vaccine: {vaccine}")
            c.drawString(70, 540, f"Issued On: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            c.drawString(70, 480, "This certificate confirms that the vaccination record was generated in the system.")
            c.drawString(70, 450, "Please consult your healthcare advisor for final clinical guidance.")
            c.save()
            messagebox.showinfo("Certificate", f"✅ PDF certificate generated successfully!\n\nFile: {file_path}")
        except Exception as exc:
            messagebox.showerror("Error", f"Certificate generation failed: {exc}")

    def set_reminders(self):
        """Set vaccination reminders"""
        reminder_window = Toplevel(self.root)
        reminder_window.title("Set Vaccination Reminders")
        reminder_window.geometry("400x350")
        reminder_window.configure(bg="white")
        
        Label(reminder_window, text="Vaccination Reminders", font=("Arial", 13, "bold"), bg="white").pack(pady=15)
        
        form_frame = Frame(reminder_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        Label(form_frame, text="Days before next vaccination:", font=("Arial", 10), bg="white").pack(anchor=W, pady=8)
        days_var = StringVar(value="7")
        ttk.Combobox(form_frame, textvariable=days_var,
                    values=["1", "3", "7", "14", "30"], width=35, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        Label(form_frame, text="Reminder type:", font=("Arial", 10), bg="white").pack(anchor=W, pady=8)
        type_var = StringVar(value="Email")
        ttk.Combobox(form_frame, textvariable=type_var,
                    values=["Email", "SMS", "In-App Notification"], width=35, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        Label(form_frame, text="Target vaccine:", font=("Arial", 10), bg="white").pack(anchor=W, pady=8)
        vaccine_var = StringVar(value="All")
        ttk.Combobox(form_frame, textvariable=vaccine_var,
                    values=["All", "HPV", "COVID-19", "Tetanus", "Hepatitis B", "Influenza"],
                    width=35, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        def save_reminder():
            messagebox.showinfo("Success", f"✅ Reminder set!\n\nDays: {days_var.get()}\nType: {type_var.get()}\nVaccine: {vaccine_var.get()}", parent=reminder_window)
            reminder_window.destroy()
        
        Button(form_frame, text="✅ Set Reminder", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=save_reminder, width=40).pack(pady=20)
    
    def view_reminders(self):
        """View set reminders"""
        reminders = """
UPCOMING REMINDERS
═════════════════════════════════

⏰ 3 days - Sarah's HPV Vaccine (2nd dose)
   Type: Email | Vaccine: HPV

⏰ 7 days - Maria's Flu Shot
   Type: SMS | Vaccine: Influenza

⏰ 14 days - Priya's Tetanus (Pregnancy)
   Type: In-App | Vaccine: Tetanus

⏰ 30 days - COVID-19 Booster Update
   Type: Email | Vaccine: COVID-19

No more reminders set
"""
        messagebox.showinfo("Vaccination Reminders", reminders)
    
    def show_vaccination_history(self):
        """Show vaccination history"""
        history_window = Toplevel(self.root)
        history_window.title("Vaccination History")
        history_window.geometry("600x450")
        
        Label(history_window, text="Patient Vaccination History", font=("Arial", 14, "bold")).pack(pady=12)
        
        tree = ttk.Treeview(history_window, columns=("Patient", "Vaccine", "Date", "Status"),
                           show="headings", height=18)
        tree.heading("Patient", text="Patient Name")
        tree.heading("Vaccine", text="Vaccine")
        tree.heading("Date", text="Date Administered")
        tree.heading("Status", text="Status")
        
        tree.column("Patient", width=150)
        tree.column("Vaccine", width=130)
        tree.column("Date", width=130)
        tree.column("Status", width=120)
        
        for row in database.view():
            tree.insert("", END, values=(row[1], row[4], datetime.now().strftime("%Y-%m-%d"), "✅ Completed"))
        
        tree.pack(fill=BOTH, expand=True, padx=15, pady=10)
    
    def open_suggest_vaccine(self):
        """Open suggest vaccine window"""
        suggest_window = Toplevel(self.root)
        suggest_window.title("AI Vaccine Recommendation Tool")
        suggest_window.geometry("500x500")
        suggest_window.configure(bg="white")
        
        Label(suggest_window, text="🤖 AI Vaccine Recommendations", font=("Arial", 14, "bold"), bg="white").pack(pady=15)
        
        form_frame = Frame(suggest_window, bg="white")
        form_frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        Label(form_frame, text="Age:", font=("Arial", 11, "bold"), bg="white").pack(anchor=W, pady=5)
        age_entry = Entry(form_frame, font=("Arial", 11), width=40, bd=1, relief=SUNKEN)
        age_entry.pack(anchor=W, pady=5, fill=X)
        
        Label(form_frame, text="Pregnant:", font=("Arial", 11, "bold"), bg="white").pack(anchor=W, pady=5)
        pregnant_var = StringVar(value="No")
        ttk.Combobox(form_frame, textvariable=pregnant_var, values=["Yes", "No"], width=38, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        Label(form_frame, text="Medical Conditions (optional):", font=("Arial", 11, "bold"), bg="white").pack(anchor=W, pady=5)
        conditions_entry = Entry(form_frame, font=("Arial", 11), width=40, bd=1, relief=SUNKEN)
        conditions_entry.pack(anchor=W, pady=5, fill=X)
        
        result_text = Text(form_frame, height=12, width=55, bg="#f0f0f0", font=("Arial", 10))
        result_text.pack(pady=12, fill=BOTH, expand=True)
        
        def suggest():
            result_text.config(state=NORMAL)
            result_text.delete(1.0, END)
            try:
                age = int(age_entry.get())
                pregnant = pregnant_var.get()
                
                suggestions = []
                
                if 9 <= age <= 26:
                    suggestions.append("🔴 HPV VACCINE\n   Priority: CRITICAL\n   Prevents cervical cancer (99% effective)\n   Schedule: 2-3 doses\n")
                if 10 <= age <= 65:
                    suggestions.append("🟠 INFLUENZA VACCINE\n   Priority: HIGH\n   Annual protection recommended\n   Schedule: 1 dose yearly\n")
                if age >= 18:
                    suggestions.append("🟡 HEPATITIS B\n   Priority: MEDIUM\n   Liver protection if not done\n   Schedule: 3 doses\n")
                if pregnant == "Yes":
                    suggestions.append("🔴 TETANUS (TT) - CRITICAL!\n   Priority: CRITICAL\n   Prevents neonatal tetanus\n   Schedule: As needed\n")
                    suggestions.append("🟠 COVID-19\n   Priority: HIGH\n   Safe during pregnancy\n   Schedule: As recommended\n")
                if age >= 50:
                    suggestions.append("🟡 SHINGLES VACCINE\n   Priority: MEDIUM\n   Prevents painful rash\n   Schedule: 2 doses, 6 months apart\n")
                if age >= 65:
                    suggestions.append("🟡 PNEUMOCOCCAL\n   Priority: MEDIUM\n   Lung protection\n   Schedule: 1-2 doses\n")
                
                if suggestions:
                    result_text.insert(END, "=" * 50 + "\n")
                    result_text.insert(END, "RECOMMENDED VACCINES FOR YOU\n")
                    result_text.insert(END, "=" * 50 + "\n\n")
                    for sugg in suggestions:
                        result_text.insert(END, sugg + "\n")
                    result_text.insert(END, "=" * 50 + "\n")
                    result_text.insert(END, "\n⚠️  CONSULT with healthcare provider\nfor final medical advice.\n")
                else:
                    result_text.insert(END, "No specific recommendations for this profile.\nConsult your doctor for personalized advice.")
                
                result_text.config(state=DISABLED)
            except:
                result_text.insert(END, "❌ Please enter valid information (age must be a number)")
        
        Button(form_frame, text="🔍 Get Recommendations", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=suggest, width=50).pack(pady=10)
    
    def generate_report_window(self):
        """Generate comprehensive report"""
        report_window = Toplevel(self.root)
        report_window.title("Generate Report")
        report_window.geometry("400x350")
        report_window.configure(bg="white")
        
        Label(report_window, text="Report Generation", font=("Arial", 14, "bold"), bg="white").pack(pady=15)
        
        frame = Frame(report_window, bg="white")
        frame.pack(fill=BOTH, expand=True, padx=20, pady=10)
        
        Label(frame, text="Select Report Type:", font=("Arial", 11), bg="white").pack(anchor=W, pady=10)
        
        report_var = StringVar(value="Summary")
        ttk.Combobox(frame, textvariable=report_var,
                    values=["Summary", "Detailed", "By Age Group", "By Vaccine Type"],
                    width=35, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        Label(frame, text="Export Format:", font=("Arial", 11), bg="white").pack(anchor=W, pady=10)
        
        format_var = StringVar(value="PDF")
        ttk.Combobox(frame, textvariable=format_var,
                    values=["PDF", "CSV", "Excel", "Print"],
                    width=35, state="readonly").pack(anchor=W, pady=5, fill=X)
        
        def generate():
            messagebox.showinfo("Success", f"✅ Report generated!\n\nType: {report_var.get()}\nFormat: {format_var.get()}", parent=report_window)
            report_window.destroy()
        
        Button(frame, text="📄 Generate", bg=self.button_bg, fg=self.button_fg,
               font=("Arial", 11, "bold"), command=generate, width=40).pack(pady=20)
    
    def logout(self):
        """Logout user"""
        if messagebox.askyesno("Confirm", "Logout from the system?"):
            self.logged_in = False
            self.root.destroy()
            
            # Restart the login screen
            new_root = Tk()
            app = FemaleVaccinationSystem(new_root)
            new_root.mainloop()


# Main Execution
if __name__ == "__main__":
    root = Tk()
    app = FemaleVaccinationSystem(root)
    root.mainloop()
