import logging

# Create a logger for this module.
# __name__ ensures logs are labelled with this file's name,
# which helps when debugging larger projects with multiple modules.
logger = logging.getLogger(__name__)


# Custom exception for sequence-related errors.
# Using a domain-specific exception makes:
# - error messages clearer
# - unit testing easier (pytest can check for this exact exception)
class SequenceError(Exception):
    pass


def get_translation_codes():
    """
    Return the standard RNA genetic code.

    Notes
    -----
    This function returns a fresh dictionary each time it is called.

    Why?
    ----
    This avoids accidental modification of a global variable when we
    introduce special cases (e.g. selenocysteine). Each translation run
    starts with a clean genetic code.
    """
    return {
        "uuu": "F", "uuc": "F",
        "uua": "L", "uug": "L", "cuu": "L", "cuc": "L", "cua": "L", "cug": "L",
        "ucu": "S", "ucc": "S", "uca": "S", "ucg": "S", "agu": "S", "agc": "S",
        "uau": "Y", "uac": "Y",
        "uaa": "*", "uag": "*", "uga": "*",  # Stop codons terminate translation
        "ugu": "C", "ugc": "C",
        "ugg": "W",
        "ccu": "P", "ccc": "P", "cca": "P", "ccg": "P",
        "cau": "H", "cac": "H",
        "caa": "Q", "cag": "Q",
        "cgu": "R", "cgc": "R", "cga": "R", "cgg": "R", "aga": "R", "agg": "R",
        "auu": "I", "auc": "I", "aua": "I",
        "aug": "M",  # Canonical start codon
        "acu": "T", "acc": "T", "aca": "T", "acg": "T",
        "aau": "N", "aac": "N",
        "aaa": "K", "aag": "K",
        "gau": "D", "gac": "D",
        "gaa": "E", "gag": "E",
        "guu": "V", "guc": "V", "gua": "V", "gug": "V",
        "gcu": "A", "gcc": "A", "gca": "A", "gcg": "A",
        "ggu": "G", "ggc": "G", "gga": "G", "ggg": "G"
    }


# Allowed human start codons (RNA form)
# NOTE:
# AUG is the canonical start codon, but alternative start codons
# are observed in specific biological contexts.
_human_start_codons = ['aug', 'uug', 'cug', 'gug', 'auu', 'auc', 'aua', 'acg']


def transcribe(dna_sequence):
    """
    Transcribe a DNA sequence to RNA.

    Steps
    -----
    1. Clean input (remove whitespace)
    2. Validate DNA sequence
    3. Replace T with U
    4. Return RNA in lowercase format
    """

    logger.info(f"Transcribing DNA: {dna_sequence}")

    # Remove whitespace (handles FASTA-style or formatted input)
    dna_sequence_stripped = "".join(dna_sequence.split())

    if dna_sequence_stripped != dna_sequence:
        logger.warning("Whitespace removed from DNA sequence")

    # Validate cleaned DNA
    is_dna(dna_sequence_stripped)

    # Perform transcription (T → U) and convert to lowercase
    rna_sequence = dna_sequence_stripped.replace("T", "U").lower()

    logger.info(f"Transcribed RNA: {rna_sequence}")

    return rna_sequence


def translate(rna_sequence, start_position=1, modified_aa=None):
    """
    Translate an RNA sequence into a protein sequence.

    Parameters
    ----------
    rna_sequence : str
        RNA sequence (lowercase expected)
    start_position : int
        1-based start position (biological convention)
    modified_aa : str, optional
        Allows simulation of special amino acids (e.g. "Sec")

    Notes
    -----
    This implementation includes:
    - Validation of RNA input
    - Start codon enforcement
    - Handling of incomplete codons
    - Polyadenylation-based completion of stop codons
    - Simplified selenocysteine (Sec) incorporation

    This models real biological edge cases while remaining computationally simple.
    """

    logger.info(f"Translating RNA from position {start_position}: {rna_sequence}")

    # -------------------------
    # STEP 1: CLEAN INPUT
    # -------------------------
    stripped_rna_sequence = "".join(rna_sequence.split())

    if stripped_rna_sequence != rna_sequence:
        logger.warning("Whitespace removed from RNA sequence")

    # -------------------------
    # STEP 2: VALIDATE RNA
    # -------------------------
    is_rna(stripped_rna_sequence)

    # -------------------------
    # STEP 3: APPLY START POSITION
    # -------------------------
    # Convert 1-based indexing (biology) → 0-based indexing (Python)
    translate_this = stripped_rna_sequence[start_position - 1:]

    # -------------------------
    # STEP 4: SPLIT INTO CODONS
    # -------------------------
    codons = [
        translate_this[i:i + 3]
        for i in range(0, len(translate_this), 3)
    ]

    # Ensure sequence is long enough
    if not codons or len(codons[0]) < 3:
        raise SequenceError("RNA sequence too short to translate")

    # Validate start codon
    if codons[0] not in _human_start_codons:
        raise SequenceError(
            f"Invalid start codon: '{codons[0]}' "
            f"is not a recognised human start codon {_human_start_codons}"
        )

    # -------------------------
    # STEP 5: GET GENETIC CODE
    # -------------------------
    codon_table = get_translation_codes()

    # -------------------------
    # OPTIONAL: MODIFIED AMINO ACIDS
    # -------------------------
    # Selenocysteine (Sec, "U") is encoded by UGA under specific conditions.
    #
    # NOTE:
    # In real biology, this requires a SECIS element in the 3' UTR and
    # associated translation machinery.
    #
    # In this simplified model, if enabled, ALL "uga" codons are translated
    # as selenocysteine.
    if modified_aa in ["Sec", "U"]:
        logger.warning(
            "Using simplified selenocysteine model: all 'uga' codons will be translated as 'U'"
        )
        codon_table["uga"] = "U"

    protein_sequence = ""

    # -------------------------
    # STEP 6: TRANSLATION LOOP
    # -------------------------
    for i, codon in enumerate(codons):

        # ===== FULL CODON =====
        if len(codon) == 3:

            aa = codon_table.get(codon)

            if aa is None:
                raise SequenceError(f"Unknown codon: {codon}")

            protein_sequence += aa

            # Stop translation at stop codon
            if aa == "*":
                logger.info(f"Stop codon reached at codon {codon}")
                break

        # ===== INCOMPLETE CODON =====
        else:
            logger.warning(f"Incomplete codon {codon} skipped.")

            # We want to know if this is the last codon in the list
            # Example:
            # If codons = ["aug", "gcu", "uaa"]
            # Their indices are:   0      1      2
            # The last index is len(codons) (1 → 3) - 1 = 2
            #
            # So if i == 2, we are at the last codon
            is_last_codon = (i == len(codons) - 1)

            # -------------------------
            # POLYADENYLATION HANDLING
            # -------------------------
            # Some transcripts contain incomplete stop codons (e.g. "ua")
            # which can be completed by addition of an adenine (poly(A) tail)
            # to form a full stop codon (e.g. "uaa").
            #
            # Reference coding sequences often omit the poly(A) tail,
            # so this behaviour may need to be reconstructed computationally.
            if len(codon) == 2 and is_last_codon and codon in ["ua", "ug"]:

                corrected_codon = f"{codon}a"

                aa = codon_table.get(corrected_codon)

                if aa is None:
                    raise SequenceError(f"Invalid corrected codon: {corrected_codon}")

                if aa == "*":
                    logger.info(
                        f"Stop codon formed by polyadenylation: {corrected_codon}"
                    )
                    protein_sequence += aa
                    break

            else:
                raise SequenceError(f"Unknown codon: {codon}")

    logger.info(f"Translated protein: {protein_sequence}")

    # Check that translation produced a peptide
    if not protein_sequence:
        raise SequenceError(
            "Invalid CDS: translation produced an empty peptide"
        )

    # Check that translation terminates properly
    if not protein_sequence.endswith("*"):
        raise SequenceError(
            "Invalid CDS: translation does not terminate with an in-frame stop codon (*)"
        )

    return protein_sequence


def is_dna(dna_sequence):
    """
    Validate a DNA sequence (uppercase A/T/G/C only).
    """

    if not dna_sequence.isupper():
        raise SequenceError(
            "DNA sequences should be uppercase according to IUPAC standards."
        )

    for pos, base in enumerate(dna_sequence, start=1):
        if base not in ["A", "T", "G", "C"]:
            raise SequenceError(f"Non-DNA base {base} at position {pos}")

    logger.info("DNA sequence validation successful.")
    return True


def is_rna(rna_sequence):
    """
    Validate an RNA sequence (lowercase a/u/g/c only).
    """

    if not rna_sequence.islower():
        raise SequenceError(
            "RNA sequences should be lowercase according to IUPAC standards."
        )

    for pos, base in enumerate(rna_sequence, start=1):
        if base not in ["g", "c", "a", "u"]:
            raise SequenceError(f"Non-RNA base {base} at position {pos}")

    logger.info("RNA sequence validation successful.")
    return True
