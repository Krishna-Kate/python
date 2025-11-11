# hospital_system.py
from datetime import datetime
from typing import List, Optional, Tuple

# ---- Basic domain classes ----

class Patient:
    def __init__(self, patient_id: int, name: str, age: int, gender: str, contact: str):
        self.id = patient_id
        self.name = name
        self.age = age
        self.gender = gender
        self.contact = contact
        self.admitted_on: Optional[datetime] = None

    def admit(self):
        self.admitted_on = datetime.now()

    def discharge(self):
        self.admitted_on = None

    def __str__(self):
        return f"Patient[{self.id}] {self.name} ({self.age}/{self.gender})"


class Doctor:
    def __init__(self, doctor_id: int, name: str, specialization: str, fee: float):
        self.id = doctor_id
        self.name = name
        self.specialization = specialization
        self.fee = fee

    def __str__(self):
        return f"Dr.{self.name} ({self.specialization}) - Fee: {self.fee}"


class Appointment:
    def __init__(self, appointment_id: int, patient: Patient, doctor: Doctor, when: datetime):
        self.id = appointment_id
        self.patient = patient
        self.doctor = doctor
        self.when = when
        self.status = "Scheduled"  # Scheduled, Completed, Cancelled

    def complete(self):
        self.status = "Completed"

    def cancel(self):
        self.status = "Cancelled"

    def __str__(self):
        return f"Appt[{self.id}] {self.patient.name} with {self.doctor.name} on {self.when.strftime('%Y-%m-%d %H:%M')} - {self.status}"


# ---- Simple billing class ----

class Bill:
    def __init__(self, bill_id: int, patient: Patient):
        self.id = bill_id
        self.patient = patient
        self.items: List[Tuple[str, float]] = []  # (description, amount)
        self.paid = False
        self.paid_on: Optional[datetime] = None

    def add_item(self, description: str, amount: float):
        if amount < 0:
            raise ValueError("amount must be non-negative")
        self.items.append((description, float(amount)))

    def total(self) -> float:
        # sum digit-by-digit like a careful human (simple addition here)
        total_value = 0.0
        for desc, amt in self.items:
            total_value = total_value + amt
        return total_value

    def pay(self):
        if self.paid:
            raise RuntimeError("bill already paid")
        self.paid = True
        self.paid_on = datetime.now()

    def invoice(self) -> str:
        lines = []
        lines.append(f"Invoice #{self.id} for {self.patient.name}")
        lines.append("-" * 40)
        for desc, amt in self.items:
            lines.append(f"{desc:30} {amt:8.2f}")
        lines.append("-" * 40)
        lines.append(f"{'TOTAL':30} {self.total():8.2f}")
        lines.append(f"Paid: {'Yes' if self.paid else 'No'}")
        if self.paid_on:
            lines.append(f"Paid on: {self.paid_on.strftime('%Y-%m-%d %H:%M')}")
        return "\n".join(lines)

    def __str__(self):
        return f"Bill[{self.id}] Patient:{self.patient.name} Total:{self.total():.2f} Paid:{self.paid}"


# ---- Hospital system to glue everything together ----

class HospitalSystem:
    def __init__(self):
        self._patients: List[Patient] = []
        self._doctors: List[Doctor] = []
        self._appointments: List[Appointment] = []
        self._bills: List[Bill] = []

        # very simple id counters
        self._next_patient_id = 1
        self._next_doctor_id = 1
        self._next_appointment_id = 1
        self._next_bill_id = 1

    # Patient operations
    def register_patient(self, name: str, age: int, gender: str, contact: str) -> Patient:
        p = Patient(self._next_patient_id, name, age, gender, contact)
        self._next_patient_id += 1
        self._patients.append(p)
        print(f"[INFO] Registered {p}")
        return p

    def find_patient(self, patient_id: int) -> Optional[Patient]:
        for p in self._patients:
            if p.id == patient_id:
                return p
        return None

    # Doctor operations
    def add_doctor(self, name: str, specialization: str, fee: float) -> Doctor:
        d = Doctor(self._next_doctor_id, name, specialization, fee)
        self._next_doctor_id += 1
        self._doctors.append(d)
        print(f"[INFO] Added {d}")
        return d

    def find_doctor(self, doctor_id: int) -> Optional[Doctor]:
        for d in self._doctors:
            if d.id == doctor_id:
                return d
        return None

    # Appointment operations
    def schedule_appointment(self, patient_id: int, doctor_id: int, when: datetime) -> Appointment:
        patient = self.find_patient(patient_id)
        doctor = self.find_doctor(doctor_id)
        if not patient:
            raise ValueError("patient not found")
        if not doctor:
            raise ValueError("doctor not found")
        appt = Appointment(self._next_appointment_id, patient, doctor, when)
        self._next_appointment_id += 1
        self._appointments.append(appt)
        print(f"[INFO] Scheduled {appt}")
        return appt

    def list_appointments(self) -> List[Appointment]:
        return list(self._appointments)

    # Billing operations
    def create_bill(self, patient_id: int) -> Bill:
        patient = self.find_patient(patient_id)
        if not patient:
            raise ValueError("patient not found")
        bill = Bill(self._next_bill_id, patient)
        self._next_bill_id += 1
        self._bills.append(bill)
        print(f"[INFO] Created {bill}")
        return bill

    def find_bill(self, bill_id: int) -> Optional[Bill]:
        for b in self._bills:
            if b.id == bill_id:
                return b
        return None

    # small helpers for demo / reporting
    def report_patients(self):
        print("Patients:")
        for p in self._patients:
            print(" -", p)

    def report_doctors(self):
        print("Doctors:")
        for d in self._doctors:
            print(" -", d)

    def report_bills(self):
        print("Bills:")
        for b in self._bills:
            print(" -", b)


# ---- Demo usage ----
if __name__ == "__main__":
    hs = HospitalSystem()

    # Register some doctors and patients
    dr_rao = hs.add_doctor("A. Rao", "Cardiology", 1200.0)
    dr_mehta = hs.add_doctor("P. Mehta", "General Physician", 500.0)

    pat_k = hs.register_patient("Krishna Katekhaye", 19, "M", "9876543210")
    pat_s = hs.register_patient("Siddhi Sharma", 22, "F", "9123456780")

    # Schedule appointments
    appt1 = hs.schedule_appointment(pat_k.id, dr_rao.id, datetime(2025, 11, 15, 10, 30))
    appt2 = hs.schedule_appointment(pat_s.id, dr_mehta.id, datetime(2025, 11, 15, 11, 0))

    # Create a bill for Krishna
    bill1 = hs.create_bill(pat_k.id)
    # add doctor consultation
    bill1.add_item(f"Consultation - {dr_rao.name}", dr_rao.fee)
    # add some medicines and tests
    bill1.add_item("ECG", 800.0)
    bill1.add_item("Aspirin (10 tablets)", 50.0)

    print()
    print(bill1.invoice())
    print()

    # Pay the bill
    bill1.pay()
    print("After payment:")
    print(bill1.invoice())

    # Show quick reports
    print()
    hs.report_patients()
    hs.report_doctors()
    hs.report_bills()
