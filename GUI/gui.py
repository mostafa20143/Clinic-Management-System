from operator import index

import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import date
#===========
from services.patient_service import *
from services.doctor_service import *
from services.department_service import *
from services.staff_service import *
from services.appointment_service import *
from services.medical_history_service import *
from services.medical_visit_service import *
from services.medicine_service import *
from services.prescription_service import *
from services.prescription_item_service import *
from services.medical_service_service import *
from services.visit_service_service import *
from services.lab_test_service import *
from services.lab_order_service import *
from services.invoice_service import *
from services.payment_service import *
from services.queue_ticket_service import *
from services.waitlist_service import *
from services.report_service import *
#===========


ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# Field definitions follow the supplied GUI specification.
SCREENS = {
    "Patients": [
        ("Patient_ID", "ID"), ("Patient_Name", "text"), ("Date_Of_Birth", "date"),
        ("Gender", "choice:Male,Female"), ("Phone", "text"), ("Email", "text"),
        ("Address", "text"), ("Blood_Type", "choice:A+,A-,B+,B-,AB+,AB-,O+,O-"),
        ("Emergency_Phone", "text")
    ],
    "Doctors": [("Doctor_ID","ID"),("Doctor_Name","text"),("Phone","text"),  ("Email", "text"),("Experience", "number"),
    ("Consultation_Fee", "number"),("Department","text")],

    "Staff": [("Staff_ID", "ID"),("Staff_Name", "text"),
        ("Job_Title", "text"),("Phone", "text"),("Salary", "number"),("Department_ID", "number"),],    "Departments": [("Department_ID","ID"),("Department_Name","text")],
        "Appointments": [
        ("Appointment_ID", "ID"),
        ("Patient_ID", "number"),
        ("Doctor_ID", "number"),
        ("Appointment_Date", "date"),
        ("Appointment_Time", "text"),
        ("Status", "choice:Scheduled,Completed,Cancelled,No-Show"),
    ],
   "Waitlist": [
    ("Waitlist_ID", "ID"),
    ("Patient_ID", "number"),
    ("Doctor_ID", "number"),
    ("Preferred_Date", "date"),
    ("Status", "choice:Waiting,Notified,Booked,Expired"),
],
    "Queue": [
    ("Ticket_ID", "ID"),
    ("Appointment_ID", "number"),
    ("Queue_Number", "number"),
    ("Estimated_Wait_Time", "number"),
    ("Queue_Status", "choice:Waiting,Called,In Consultation,Done,Skipped"),
],
    "Medical History": [
    ("History_ID", "ID"),
    ("Patient_ID", "number"),
    ("Medical_Condition", "text"),
    ("Allergies", "multiline"),
    ("Previous_Surgeries", "multiline"),
    ("Chronic_Diseases", "multiline"),
],          
    "Medical Visits": [
    ("Visit_ID", "ID"),
    ("Appointment_ID", "number"),
    ("Visit_Date", "date"),
    ("Symptoms", "multiline"),
    ("Diagnosis", "multiline"),
    ("Doctor_Notes", "multiline"),
    ("Follow_Up_Date", "date"),
],
    "Medicines": [
    ("Medicine_ID", "ID"),
    ("Medicine_Name", "text"),
    ("Manufacturer", "text"),
    ("Description", "multiline"),
],
   "Lab Tests": [
    ("Test_ID", "ID"),
    ("Test_Name", "text"),
    ("Test_Type", "text"),
    ("Test_Cost", "number"),
],
    "Medical Services": [
    ("Service_ID", "ID"),
    ("Service_Name", "text"),
    ("Description", "multiline"),
    ("Service_Cost", "number"),
],
    "Prescriptions": [
    ("Prescription_ID", "ID"),
    ("Visit_ID", "number"),
    ("Prescription_Date", "date"),
],
    "Invoices": [
    ("Invoice_ID", "ID"),
    ("Visit_ID", "number"),
    ("Invoice_Date", "date"),
    ("Total_Amount", "number"),
    ("Discount", "number"),
    ("Payment_Status", "choice:Unpaid,Partially Paid,Paid"),
    ("Final_Amount", "ID"),
],
"Payments": [
    ("Payment_ID", "ID"),
    ("Invoice_ID", "number"),
    ("Payment_Date", "date"),
    ("Amount", "number"),
    ("Payment_Method", "choice:Cash,Credit Card,Debit Card,Insurance,Online"),
],
"Lab Orders": [
    ("Lab_Order_ID", "ID"),
    ("Visit_ID", "number"),
    ("Test_ID", "number"),
    ("Order_Date", "date"),
    ("Result", "multiline"),
    ("Status", "choice:Ordered,In Progress,Completed,Cancelled"),
],
"Visit Services": [
    ("Visit_Service_ID", "ID"),
    ("Visit_ID", "number"),
    ("Service_ID", "number"),
    ("Quantity", "number"),
],
}

SEED = {
    "Patients": [
        {"Patient_ID":"P-1001","Patient_Name":"Ahmed Hassan","Date_Of_Birth":"1998-04-12","Gender":"Male","Phone":"01000000001","Email":"ahmed@example.com","Address":"Giza","Blood_Type":"A+","Emergency_Phone":"01000000002"},
        {"Patient_ID":"P-1002","Patient_Name":"Mona Ali","Date_Of_Birth":"2001-09-20","Gender":"Female","Phone":"01000000003","Email":"mona@example.com","Address":"Cairo","Blood_Type":"O+","Emergency_Phone":"01000000004"}
    ],
    "Doctors":[{"Doctor_ID":"D-01","Doctor_Name":"Dr. Sara","Phone":"01100000001","Department":"General Medicine"}],
    "Departments":[{"Department_ID":"DEP-01","Department_Name":"General Medicine"}],
    "Appointments":[{"Appointment_ID":"A-001","Patient":"Ahmed Hassan","Doctor":"Dr. Sara","Appointment_Date":str(date.today()),"Appointment_Time":"10:30","Booking_Date":str(date.today()),"Status":"Confirmed"}]
}
REPORTS_PAGE = "Business Reports (Operational Lists)"

OPERATIONAL_REPORTS = [
    "Appointment Details",
    "Visit Details",
    "Prescription Details",
    "Invoice Summary",
    "Queue Today",
]
class ClinicApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Clinic Management System")
        self.geometry("1400x820")
        self.minsize(1100, 680)
        self.data = {name: [dict(row) for row in SEED.get(name, [])] for name in SCREENS}
        self.data["Patients"] = get_patients()
        self.data["Doctors"] = get_doctors()
        self.data["Departments"] = get_departments()
        self.data["Staff"] = get_staff()
        self.data["Appointments"] = get_appointments()
        self.data["Medical History"] = get_medical_history()
        self.data["Medical Visits"] = get_medical_visits()
        self.data["Medicines"] = get_medicines()
        self.data["Prescriptions"] = get_prescriptions()
        self.data["Prescription Items"] = get_prescription_items()
        self.data["Medical Services"] = get_medical_services()
        self.data["Visit Services"] = get_visit_services()
        self.data["Lab Tests"] = get_lab_tests()
        self.data["Lab Orders"] = get_lab_orders()
        self.data["Invoices"] = get_invoices()
        self.data["Payments"] = get_payments()
        self.data["Queue"] = get_queue_tickets()
        self.data["Waitlist"] = get_waitlist()









        self.current_page = None
        self.sidebar = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color="#14263D")
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)
        ctk.CTkLabel(self.sidebar, text="CLINIC\nMANAGEMENT", font=("Arial", 22, "bold"),
                     text_color="white", justify="left").pack(anchor="w", padx=22, pady=(28, 24))
        self.nav = ctk.CTkScrollableFrame(self.sidebar, fg_color="transparent")
        self.nav.pack(fill="both", expand=True, padx=10, pady=4)
        items = ["Dashboard"] + list(SCREENS.keys())+ [REPORTS_PAGE]
        for item in items:
            ctk.CTkButton(self.nav, text=item, anchor="w", height=39, corner_radius=8,
                          fg_color="transparent", hover_color="#284563",
                          command=lambda p=item: self.show_page(p)).pack(fill="x", pady=3)
        ctk.CTkLabel(self.sidebar, text="Desktop • Python", text_color="#AAB8C8").pack(pady=15)

        self.main = ctk.CTkFrame(self, fg_color="#F3F6FA", corner_radius=0)
        self.main.pack(side="right", fill="both", expand=True)
        self.top = ctk.CTkFrame(self.main, height=72, fg_color="white", corner_radius=0)
        self.top.pack(fill="x")
        self.page_title = ctk.CTkLabel(self.top, text="Dashboard", font=("Arial", 24, "bold"), text_color="#14263D")
        self.page_title.pack(side="left", padx=28, pady=20)
        ctk.CTkLabel(self.top, text="Clinic Staff  •  Administrator", text_color="#64748B").pack(side="right", padx=28)
        self.content = ctk.CTkFrame(self.main, fg_color="transparent")
        self.content.pack(fill="both", expand=True, padx=24, pady=22)
        self.show_page("Dashboard")

    def clear_content(self):
        for child in self.content.winfo_children():
            child.destroy()

    def show_page(self, page):
        self.current_page = page
        self.page_title.configure(text=page)
        self.clear_content()
        if page == "Dashboard":
            self.dashboard()
        elif page == REPORTS_PAGE:
            self.business_reports_page()
        else:
            self.data_page(page)

    def dashboard(self):
        ctk.CTkLabel(self.content, text="Overview", font=("Arial", 22, "bold"),
                     text_color="#14263D").pack(anchor="w", pady=(0, 16))
        cards = ctk.CTkFrame(self.content, fg_color="transparent")
        cards.pack(fill="x")
        metrics = [
            ("Total Patients", len(self.data["Patients"])),
            ("Doctors", len(self.data["Doctors"])),
            ("Appointments", len(self.data["Appointments"])),
           (
    "Pending Lab Orders",
    sum(
        1 for order in self.data["Lab Orders"]
        if order.get("Status") in ("Ordered", "In Progress")
    ),
),
            ("Unpaid Invoices", sum(1 for x in self.data["Invoices"] if x.get("Payment_Status","Unpaid")!="Paid"))
        ]
        for title, value in metrics:
            card = ctk.CTkFrame(cards, fg_color="white", corner_radius=12)
            card.pack(side="left", fill="both", expand=True, padx=6)
            ctk.CTkLabel(card, text=title, text_color="#64748B", font=("Arial", 13)).pack(anchor="w", padx=15, pady=(16,5))
            ctk.CTkLabel(card, text=str(value), text_color="#14263D", font=("Arial", 28, "bold")).pack(anchor="w", padx=15, pady=(0,16))
        shortcuts = ctk.CTkFrame(self.content, fg_color="white", corner_radius=12)
        shortcuts.pack(fill="x", pady=22)
        ctk.CTkLabel(shortcuts, text="Quick actions", font=("Arial", 18, "bold"),
                     text_color="#14263D").pack(anchor="w", padx=18, pady=(16,10))
        row = ctk.CTkFrame(shortcuts, fg_color="transparent")
        row.pack(anchor="w", padx=12, pady=(0,16))
        for label, target in [("Add Patient","Patients"),("Book Appointment","Appointments"),("Create Medical Visit","Medical Visits")]:
            ctk.CTkButton(row, text=label, command=lambda p=target:self.open_form(p),
                          fg_color="#2463A6", height=38).pack(side="left", padx=6)
        ctk.CTkLabel(self.content, text="Recent appointments", font=("Arial", 18, "bold"),
                     text_color="#14263D").pack(anchor="w", pady=(4,8))
        self.render_table(self.content, "Appointments", compact=True)
    #===============================================#
    def business_reports_page(self):
        reports = [
            "Appointment Details",
            "Visit Details",
            "Prescription Details",
            "Invoice Summary",
            "Queue Today",
        ]

        ctk.CTkLabel(
            self.content,
            text="Operational Lists",
            font=("Arial", 22, "bold"),
            text_color="#14263D",
        ).pack(anchor="w", pady=(0, 16))

        for report_name in reports:
            ctk.CTkButton(
                self.content,
                text=report_name,
                height=52,
                fg_color="#678285",
                text_color="#1E143D",
                hover_color="#E5F0EE",
                command=lambda name=report_name: self.show_report(name),
            ).pack(fill="x", pady=5, padx=4)


    def show_report(self, report_name):
        report_functions = {
            "Appointment Details": get_appointment_details,
            "Visit Details": get_visit_details,
            "Prescription Details": get_prescription_details,
            "Invoice Summary": get_invoice_summary,
            "Queue Today": get_queue_today,
        }

        try:
            rows = report_functions[report_name]()
        except Exception as error:
            messagebox.showerror("Report error", str(error), parent=self)
            return

        self.clear_content()
        self.page_title.configure(text=report_name)

        ctk.CTkButton(
            self.content,
            text="Back to Business Reports",
            command=lambda: self.show_page(REPORTS_PAGE),
        ).pack(anchor="w", pady=(0, 10))

        columns = list(rows[0].keys()) if rows else ["No data"]
        tree = ttk.Treeview(self.content, columns=columns, show="headings")

        for column in columns:
            tree.heading(column, text=column.replace("_", " "))
            tree.column(column, width=150, minwidth=100, anchor="w")

        tree.pack(fill="both", expand=True)

        for row in rows:
            tree.insert("", "end", values=[row.get(column, "") for column in columns])
















    #=======================================================#
    def render_table(self, parent, page, compact=False):
        wrap = ctk.CTkFrame(parent, fg_color="white", corner_radius=10)
        wrap.pack(fill="both", expand=True, pady=(4,0))
        cols = [f[0] for f in SCREENS[page]]
        if compact:
            cols = cols[:6]
        tree_frame = ctk.CTkFrame(wrap, fg_color="white")
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)
        tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=6 if compact else 15)
        vs = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        hs = ttk.Scrollbar(tree_frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vs.set, xscrollcommand=hs.set)
        for col in cols:
            tree.heading(col, text=col.replace("_"," "))
            tree.column(col, width=145, minwidth=100, anchor="w")
        tree.grid(row=0,column=0,sticky="nsew")
        vs.grid(row=0,column=1,sticky="ns")
        hs.grid(row=1,column=0,sticky="ew")
        tree_frame.grid_rowconfigure(0,weight=1); tree_frame.grid_columnconfigure(0,weight=1)
        for row in self.data[page]:
            tree.insert("", "end", values=[row.get(c,"") for c in cols])
        return tree

    def data_page(self, page):
        toolbar = ctk.CTkFrame(self.content, fg_color="transparent")
        toolbar.pack(fill="x", pady=(0,12))
        search = ctk.CTkEntry(toolbar, placeholder_text=f"Search {page.lower()}...", width=280, height=38)
        search.pack(side="left")
        table_holder = ctk.CTkFrame(self.content, fg_color="transparent")
        table_holder.pack(fill="both", expand=True)
        tree = self.render_table(table_holder, page)
        def refresh(query=""):
            if page == "Patients":
                self.data["Patients"] = get_patients()
            elif page == "Doctors":
                self.data["Doctors"] = get_doctors()
            elif page == "Departments":
                self.data["Departments"] = get_departments()
            elif page == "Staff":
                self.data["Staff"] = get_staff()
            elif page == "Appointments":
                self.data["Appointments"] = get_appointments()    
            elif page == "Medical History":
                self.data["Medical History"] = get_medical_history()
            elif page == "Medical Visits":
                self.data["Medical Visits"] = get_medical_visits()        
            elif page == "Medicines":
                self.data["Medicines"] = get_medicines()
            elif page == "Prescriptions":
                self.data["Prescriptions"] = get_prescriptions()
            elif page == "Prescription Items":
                self.data["Prescription Items"] = get_prescription_items()
            elif page == "Medical Services":
                self.data["Medical Services"] = get_medical_services()
            elif page == "Medical Services":
                self.data["Medical Services"] = get_medical_services()
            elif page == "Visit Services":
                self.data["Visit Services"] = get_visit_services()
            elif page == "Lab Tests":
                self.data["Lab Tests"] = get_lab_tests()
            elif page == "Lab Orders":
                self.data["Lab Orders"] = get_lab_orders()
            elif page == "Invoices":
                self.data["Invoices"] = get_invoices()
            elif page == "Payments":
                self.data["Payments"] = get_payments()
            elif page == "Queue":
                self.data["Queue"] = get_queue_tickets()
            elif page == "Waitlist":
                self.data["Waitlist"] = get_waitlist()            















            for item in tree.get_children(): tree.delete(item)
            cols = [f[0] for f in SCREENS[page]]
            q = query.strip().lower()
            for row in self.data[page]:
                if not q or any(q in str(row.get(c,"")).lower() for c in cols):
                    tree.insert("", "end", values=[row.get(c,"") for c in cols])
        ctk.CTkButton(toolbar, text="Search", command=lambda:refresh(search.get()), width=90).pack(side="left", padx=8)
        ctk.CTkButton(toolbar, text="Refresh", command=lambda:refresh(), width=90,
                      fg_color="#64748B").pack(side="left")
        ctk.CTkButton(toolbar, text="+ Add New", command=lambda:self.open_form(page),
                      width=110, fg_color="#16845B").pack(side="right")
        actions = ctk.CTkFrame(self.content, fg_color="transparent")
        actions.pack(fill="x", pady=10)
        def selected_index():
            sel = tree.selection()
            if not sel: 
                messagebox.showinfo("Select record","Please select a record first.")
                return None
            vals = tree.item(sel[0], "values")
            key = SCREENS[page][0][0]
            return next((i for i,r in enumerate(self.data[page]) if str(r.get(key,""))==str(vals[0])), None)
        ctk.CTkButton(actions, text="View / Edit selected", command=lambda:self.edit_selected(page, selected_index()),
                      fg_color="#2463A6").pack(side="left", padx=(0,8))
        ctk.CTkButton(actions, text="Delete selected", command=lambda:self.delete_selected(page, selected_index()),
                      fg_color="#B93838", hover_color="#922B2B").pack(side="left")

    def open_form(self, page, index=None):
        record = self.data[page][index].copy() if index is not None else {}
        win = ctk.CTkToplevel(self)
        win.title(("Edit " if index is not None else "Add ") + page)
        win.geometry("650x720")
        win.transient(self)
        win.grab_set()
        ctk.CTkLabel(win, text=("Edit " if index is not None else "Add ") + page,
                     font=("Arial",22,"bold"), text_color="#14263D").pack(anchor="w", padx=22, pady=(18,10))
        form = ctk.CTkScrollableFrame(win, fg_color="transparent")
        form.pack(fill="both", expand=True, padx=18, pady=8)
        widgets = {}
        for field, kind in SCREENS[page]:
            if kind == "ID":
                continue
            ctk.CTkLabel(form, text=field.replace("_"," "), font=("Arial",13,"bold")).pack(anchor="w", pady=(8,3))
            if kind == "multiline":
                w = ctk.CTkTextbox(form, height=85)
                w.pack(fill="x")
                w.insert("1.0", str(record.get(field,"")))
            elif kind.startswith("choice:"):
                options = kind.split(":",1)[1].split(",")
                w = ctk.CTkOptionMenu(form, values=options)
                w.pack(fill="x")
                if record.get(field) in options: w.set(record[field])
            else:
                w = ctk.CTkEntry(form, placeholder_text=field.replace("_"," "))
                w.pack(fill="x")
                w.insert(0, str(record.get(field,"")))
            widgets[field] = (w,kind)
        def save():
            values = {}
            for field, (w,kind) in widgets.items():
                value = w.get("1.0","end").strip() if kind=="multiline" else w.get().strip()
                if not value and field in ("Patient_Name","Doctor_Name","Staff_Name","Department_Name","Test_Name","Service_Name"):
                    messagebox.showwarning("Required field", f"{field.replace('_',' ')} is required.", parent=win); return
                if kind == "number" and value:
                    try: float(value)
                    except ValueError:
                        messagebox.showwarning("Invalid value", f"{field.replace('_',' ')} must be numeric.", parent=win); return
                values[field] = value
            id_field = SCREENS[page][0][0]
            values[id_field] = record.get(id_field) or self.next_id(page)
            if page == "Patients" and index is None:
                try:
                    add_patient(values)
                    self.data["Patients"] = get_patients()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Patients":
                try:
                    update_patient(values)
                    self.data["Patients"] = get_patients()

                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
                
            elif page == "Doctors" and index is None:
                try:
                    add_doctor(values)
                    self.data["Doctors"] = get_doctors()

                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Doctors":
                try:
                    update_doctor(values)
                    self.data["Doctors"] = get_doctors()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Staff" and index is None:
                try:
                    add_staff(values)
                    self.data["Staff"] = get_staff()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Staff":
                try:
                    update_staff(values)
                    self.data["Staff"] = get_staff()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Appointments" and index is None:
                try:
                    add_appointment(values)
                    self.data["Appointments"] = get_appointments()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Appointments":
                try:
                    values["Appointment_ID"] = record["Appointment_ID"]
                    update_appointment(values)
                    self.data["Appointments"] = get_appointments()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return   
            elif page == "Medical History" and index is None:
                try:
                    add_medical_history(values)
                    self.data["Medical History"] = get_medical_history()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Medical History":
                try:
                    values["History_ID"] = record["History_ID"]
                    update_medical_history(values)
                    self.data["Medical History"] = get_medical_history()    
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Medical Visits" and index is None:
                try:
                    add_medical_visit(values)
                    self.data["Medical Visits"] = get_medical_visits()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Medical Visits":
                try:
                    values["Visit_ID"] = record["Visit_ID"]
                    update_medical_visit(values)
                    self.data["Medical Visits"] = get_medical_visits()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Medicines" and index is None:
                try:
                    add_medicine(values)
                    self.data["Medicines"] = get_medicines()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Medicines":
                try:
                    values["Medicine_ID"] = record["Medicine_ID"]
                    update_medicine(values)
                    self.data["Medicines"] = get_medicines()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Prescriptions" and index is None:
                try:
                    add_prescription(values)
                    self.data["Prescriptions"] = get_prescriptions()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Prescriptions":
                try:
                    values["Prescription_ID"] = record["Prescription_ID"]
                    update_prescription(values)
                    self.data["Prescriptions"] = get_prescriptions()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Prescription Items" and index is None:
                try:
                    add_prescription_item(values)
                    self.data["Prescription Items"] = get_prescription_items()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Prescription Items":
                try:
                    values["Prescription_Item_ID"] = record["Prescription_Item_ID"]
                    update_prescription_item(values)
                    self.data["Prescription Items"] = get_prescription_items()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return
            elif page == "Medical Services" and index is None:
                try:
                    add_medical_service(values)
                    self.data["Medical Services"] = get_medical_services()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Medical Services":
                try:
                    values["Service_ID"] = record["Service_ID"]
                    update_medical_service(values)
                    self.data["Medical Services"] = get_medical_services()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Visit Services":
                try:
                    if index is None:
                        add_visit_service(values)
                    else:
                        values["Visit_Service_ID"] = record["Visit_Service_ID"]
                        update_visit_service(values)
                    self.data[page] = get_visit_services()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Lab Tests":
                try:
                    if index is None:
                        add_lab_test(values)
                    else:
                        values["Test_ID"] = record["Test_ID"]
                        update_lab_test(values)
                    self.data[page] = get_lab_tests()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Lab Orders":
                try:
                    if index is None:
                        add_lab_order(values)
                    else:
                        values["Lab_Order_ID"] = record["Lab_Order_ID"]
                        update_lab_order(values)
                    self.data[page] = get_lab_orders()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Invoices":
                try:
                    if index is None:
                        add_invoice(values)
                    else:
                        values["Invoice_ID"] = record["Invoice_ID"]
                        update_invoice(values)
                    self.data[page] = get_invoices()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Payments":
                try:
                    if index is None:
                        add_payment(values)
                    else:
                        values["Payment_ID"] = record["Payment_ID"]
                        update_payment(values)
                    self.data[page] = get_payments()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Queue":
                try:
                    if index is None:
                        add_queue_ticket(values)
                    else:
                        values["Ticket_ID"] = record["Ticket_ID"]
                        update_queue_ticket(values)
                    self.data[page] = get_queue_tickets()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return

            elif page == "Waitlist":
                try:
                    if index is None:
                        add_waitlist(values)
                    else:
                        values["Waitlist_ID"] = record["Waitlist_ID"]
                        update_waitlist(values)
                    self.data[page] = get_waitlist()
                except Exception as error:
                    messagebox.showerror("Database error", str(error), parent=win)
                    return













                
            elif index is None:
                self.data[page].append(values)
            else:
                self.data[page][index] = values
            win.destroy()
            self.show_page(page)
        ctk.CTkButton(win, text="Save record", command=save, height=42,
                      fg_color="#16845B").pack(fill="x", padx=22, pady=18)

    def next_id(self, page):
        field = SCREENS[page][0][0]
        return f"{page[:3].upper()}-{len(self.data[page])+1:04d}"

    def edit_selected(self, page, index):
        if index is not None: self.open_form(page,index)

    def delete_selected(self, page, index):
        if index is None:
            return

        if not messagebox.askyesno(
            "Confirm delete",
            "Are you sure you want to delete this record?",
            parent=self,
        ):
            return

        try:
            if page == "Patients":
                record_id = self.data[page][index]["Patient_ID"]
                delete_patient(record_id)
                self.data[page] = get_patients()

            elif page == "Doctors":
                record_id = self.data[page][index]["Doctor_ID"]
                delete_doctor(record_id)
                self.data[page] = get_doctors()

            elif page == "Departments":
                record_id = self.data[page][index]["Department_ID"]
                delete_department(record_id)
                self.data[page] = get_departments()

            elif page == "Staff":
                record_id = self.data[page][index]["Staff_ID"]
                delete_staff(record_id)
                self.data[page] = get_staff()
            elif page == "Appointments":
                record_id = self.data[page][index]["Appointment_ID"]
                delete_appointment(record_id)
                self.data[page] = get_appointments()
            elif page == "Medical History":
                record_id = self.data[page][index]["History_ID"]
                delete_medical_history(record_id)
                self.data[page] = get_medical_history()
            elif page == "Medical Visits":
                record_id = self.data[page][index]["Visit_ID"]
                delete_medical_visit(record_id)
                self.data[page] = get_medical_visits()
            elif page == "Medicines":
                record_id = self.data[page][index]["Medicine_ID"]
                delete_medicine(record_id)
                self.data[page] = get_medicines()
            elif page == "Prescriptions":
                record_id = self.data[page][index]["Prescription_ID"]
                delete_prescription(record_id)
                self.data[page] = get_prescriptions()    
            
            elif page == "Prescription Items":
                record_id = self.data[page][index]["Prescription_Item_ID"]
                delete_prescription_item(record_id)
                self.data[page] = get_prescription_items()  
                        
            elif page == "Medical Services":
                record_id = self.data[page][index]["Service_ID"]
                delete_medical_service(record_id)
                self.data[page] = get_medical_services()
            
            elif page == "Visit Services":
                delete_visit_service(self.data[page][index]["Visit_Service_ID"])
                self.data[page] = get_visit_services()
            elif page == "Lab Tests":
                delete_lab_test(self.data[page][index]["Test_ID"])
                self.data[page] = get_lab_tests()
            elif page == "Lab Orders":
                delete_lab_order(self.data[page][index]["Lab_Order_ID"])
                self.data[page] = get_lab_orders()
            elif page == "Invoices":
                delete_invoice(self.data[page][index]["Invoice_ID"])
                self.data[page] = get_invoices()
            elif page == "Payments":
                delete_payment(self.data[page][index]["Payment_ID"])
                self.data[page] = get_payments()
            elif page == "Queue":
                delete_queue_ticket(self.data[page][index]["Ticket_ID"])
                self.data[page] = get_queue_tickets()
            elif page == "Waitlist":
                delete_waitlist(self.data[page][index]["Waitlist_ID"])
                self.data[page] = get_waitlist()      
            
            
            
            
            
            
            
            
            else:
                del self.data[page][index]

            self.show_page(page)

        except Exception as error:
            messagebox.showerror("Database error", str(error), parent=self)

if __name__ == "__main__":
    app = ClinicApp()
    app.mainloop()