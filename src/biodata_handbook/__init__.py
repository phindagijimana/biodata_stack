"""BioDataStack companion package — biomedical data engineering utilities."""

__version__ = "0.1.0"

from biodata_handbook.dag import Task, run_dag
from biodata_handbook.fhir import walk_bundles, extract_resource_type
from biodata_handbook.manifest import emit_manifest, compute_file_sha256
from biodata_handbook.omop import fhir_to_omop_person, fhir_to_omop_condition

__all__ = [
    "Task",
    "run_dag",
    "walk_bundles",
    "extract_resource_type",
    "emit_manifest",
    "compute_file_sha256",
    "fhir_to_omop_person",
    "fhir_to_omop_condition",
]
