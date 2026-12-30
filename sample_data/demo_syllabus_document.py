# Uni Director - Syllabus Document Demonstration

import hashlib

from models.syllabus_document import SyllabusDocument


# Simulated file contents
# This is not an actual PDF file.

sample_content = b"Sample syllabus document contents"


# Generate file hash

file_hash = hashlib.sha256(
    sample_content
).hexdigest()


# Create syllabus document

document = SyllabusDocument(
    profile_id="sample-profile-id",
    original_filename="CSE_Syllabus.pdf",
    document_type="Detailed Syllabus"
)


# Record file metadata

document.update_file_metadata(
    file_size_bytes=len(sample_content),
    file_hash=file_hash
)


# Display document information

print("========== UNI DIRECTOR ==========")

print("\n----- Document Information -----")

print("Filename:", document.original_filename)

print("Document Type:", document.document_type)

print("File Size:", document.file_size_bytes, "bytes")

print("File Hash:", document.file_hash)

print("Uploaded At:", document.uploaded_at)

print("Extraction Status:", document.extraction_status)

print("Verification Status:", document.verification_status)


# Start extraction

document.start_extraction()

print("\n----- Extraction Started -----")

print("Status:", document.extraction_status)


# Simulate extracted syllabus text

sample_text = """
Course Name: Object Oriented Programming

Course Code: CSE101

Credits: 4

Unit 1:
Introduction to Object Oriented Programming

Topics:
Classes, Objects, Encapsulation, Abstraction

Unit 2:
Inheritance and Polymorphism

Topics:
Method Overloading, Method Overriding
"""


# Complete simulated extraction

document.complete_extraction(
    extracted_text=sample_text,
    total_pages=2
)


print("\n----- Extraction Completed -----")

print("Status:", document.extraction_status)

print("Total Pages:", document.total_pages)

print("\nExtracted Text:")

print(document.extracted_text)


# Check readiness before verification

print(
    "\nReady for Use:",
    document.is_ready_for_use()
)


# Simulate document review

document.mark_verified()


print("\n----- Verification Completed -----")

print(
    "Verification Status:",
    document.verification_status
)

print(
    "Ready for Use:",
    document.is_ready_for_use()
)


# Demonstrate extraction failure

failed_document = SyllabusDocument(
    profile_id="sample-profile-id",
    original_filename="Unreadable_Syllabus.pdf"
)

failed_document.start_extraction()

failed_document.fail_extraction(
    "Unable to extract readable text."
)


print("\n----- Failed Document -----")

print(
    "Filename:",
    failed_document.original_filename
)

print(
    "Status:",
    failed_document.extraction_status
)

print(
    "Error:",
    failed_document.error_message
)


# Demonstrate retry

failed_document.start_extraction()

print(
    "Status After Retry:",
    failed_document.extraction_status
)
