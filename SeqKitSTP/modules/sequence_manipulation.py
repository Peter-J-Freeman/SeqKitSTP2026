import logging

# Create a logger for this module.
# __name__ ensures the logger is tied to this file's namespace.
logger = logging.getLogger(__name__)

# Custom exception class for sequence-related errors.
# This allows us to raise meaningful, domain-specific errors
# instead of using generic Python exceptions.
class SequenceError(Exception):
    pass


def transcribe(dna_sequence):
    """
    Transcribe a DNA sequence to RNA.

    Parameters
    ----------
    dna_sequence : str
        DNA sequence to transcribe.

    Returns
    -------
    str
        Transcribed RNA sequence.
    """
    # Log the incoming sequence for traceability/debugging.
    logger.info(f"Transcribing DNA: {dna_sequence}")

    # Remove all whitespace (spaces, tabs, newlines).
    # .split() breaks the string on whitespace -> list of chunks
    # "".join(...) recombines them into a single continuous sequence
    dna_sequence_stripped = "".join(dna_sequence.split())

    # If the cleaned sequence differs, warn the user.
    # This helps highlight that input formatting was adjusted.
    if dna_sequence_stripped != dna_sequence:
        logger.warning("Whitespace removed from DNA sequence")

    # Validate that the cleaned sequence is valid DNA
    # (only A, T, G, C and uppercase).
    is_dna(dna_sequence_stripped)

    # Perform transcription:
    # Replace thymine (T) with uracil (U) to simulate RNA
    # Convert to lowercase to indicate RNA output convention
    rna_sequence = dna_sequence_stripped.replace("T", "U").lower()

    # Log the resulting RNA sequence.
    logger.info(f"Transcribed RNA: {rna_sequence}")

    # Return the final RNA sequence
    return rna_sequence


def is_dna(dna_sequence):
    """
    Validate that a sequence contains only canonical DNA bases (A, T, G, C).

    Parameters
    ----------
    dna_sequence : str
        DNA sequence to validate (uppercase).

    Returns
    -------
    bool
        True if sequence is valid DNA.

    Raises
    ------
    SequenceError
        If sequence contains invalid characters or is not uppercase.
    """

    # Check that the sequence is uppercase.
    # .isupper() returns True if all letter characters are uppercase.
    # This enforces a standard representation (important in bioinformatics).
    if not dna_sequence.isupper():
        raise SequenceError(
            "DNA sequences should be uppercase according to IUPAC standards."
        )

    # Loop through each base in the sequence.
    # enumerate() gives both the position (pos) and the base itself.
    # start=1 makes positions biologically intuitive (1-based indexing).
    for pos, base in enumerate(dna_sequence, start=1):

        # Check that each base is one of the allowed DNA nucleotides.
        if base not in ["A", "T", "G", "C"]:
            # Raise a detailed error including the invalid base and its position.
            raise SequenceError(f"Non-DNA base {base} at position {pos}")

    # Log that validation was successful.
    logger.info("DNA sequence validation successful.")

    # Return True if all checks pass.
    return True
