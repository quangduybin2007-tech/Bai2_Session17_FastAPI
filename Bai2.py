from sqlalchemy import Column, Integer, String, Date, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

# ==========================
# Bảng trung gian N - N
# ==========================
patient_medication = Table(
    "patient_medication",
    Base.metadata,
    Column("patient_id", Integer, ForeignKey("patients.id"), primary_key=True),
    Column("medication_id", Integer, ForeignKey("medications.id"), primary_key=True),
)


# ==========================
# Doctor (1 - N Patient)
# ==========================
class Doctor(Base):
    __tablename__ = "doctors"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    specialty = Column(String(100), nullable=False)

    # 1 Doctor -> N Patients
    patients = relationship(
        "Patient",
        back_populates="doctor"
    )


# ==========================
# Patient
# ==========================
class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    patient_code = Column(String(50), unique=True, nullable=False)

    # FK của quan hệ 1 - N
    doctor_id = Column(
        Integer,
        ForeignKey("doctors.id"),
        nullable=False
    )

    # N -> 1 Doctor
    doctor = relationship(
        "Doctor",
        back_populates="patients"
    )

    # 1 -> 1 Insurance
    insurance = relationship(
        "Insurance",
        back_populates="patient",
        uselist=False
    )

    # N - N Medication
    medications = relationship(
        "Medication",
        secondary=patient_medication,
        back_populates="patients"
    )


# ==========================
# Insurance (1 - 1 Patient)
# ==========================
class Insurance(Base):
    __tablename__ = "insurances"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    insurance_number = Column(String(100), nullable=False)
    expiry_date = Column(Date, nullable=False)

    # FK của quan hệ 1 - 1
    patient_id = Column(
        Integer,
        ForeignKey("patients.id"),
        unique=True,
        nullable=False
    )

    patient = relationship(
        "Patient",
        back_populates="insurance"
    )


# ==========================
# Medication (N - N Patient)
# ==========================
class Medication(Base):
    __tablename__ = "medications"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)

    patients = relationship(
        "Patient",
        secondary=patient_medication,
        back_populates="medications"
    )