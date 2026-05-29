import pytest  # pytest test framework

# Import the module under test
from SeqKitSTP.modules import sequence_manipulation

# Import the custom exception so we can test for failures
from SeqKitSTP.modules.sequence_manipulation import SequenceError


# Sequences derived from RefSeq record:
# https://www.ncbi.nlm.nih.gov/nuccore/NM_016274.6
# Note: this sequence intentionally contains whitespace and newlines
# to simulate real-world biological data formatting
sequences = {
    "dna": """
            ACAGCGCACCGGGCCGGGGGAGCGGCCGCGCTGGGCCGGGCGGGCGGGTGGCGGGGGTGCGCTCGGGGAC
            CCGGGCCGCGTGGGCGCCGGGATGGAGGGCGCCAAGGGGCGGGGAGCGGGCGTGCGTGTGTGTGCGAGTG
            CGAATGCGAGGGAGGCCGGCCTTGAGTGAAACCGGAGCTACAAAGAAGGGGAGAGTCCGGGAGCGGGAGG
            GCGCGAGGGAGGAGCGGCGGCGCCGGGGCAGCTCCGACGCCCTCCCGCGGGGAAGGAGCCCCCGCGGTGC
            CGCCGAGGCCCCGACGCGGGGCCGCCCCTCGGCTCGCCGCCCCGCGCCCGCGCCCGCTGGGAATGATGAA
            GAAGAACAATTCCGCCAAGCGGGGACCTCAGGATGGAAACCAGCAGCCTGCACCGCCCGAGAAGGTCGGC
            TGGGTCCGGAAATTCTGCGGGAAAGGGATTTTCAGGGAGATTTGGAAAAACCGCTATGTGGTGCTGAAAG
            GGGACCAGCTCTACATCTCTGAGAAGGAGGTAAAAGATGAGAAAAATATTCAAGAGGTATTTGACCTGAG
            TGACTATGAGAAGTGTGAAGAGCTCCGGAAGTCCAAGAGCAGGAGCAAGAAAAATCATAGCAAGTTTACT
            CTTGCCCACTCCAAACAGCCCGGTAACACGGCACCCAACCTGATCTTCCTGGCAGTGAGTCCAGAAGAGA
            AGGAATCGTGGATCAATGCCCTCAACTCTGCCATCACCCGAGCCAAGAACCGTATCTTGGATGAGGTCAC
            CGTTGAGGAGGACAGCTATCTTGCCCATCCCACTCGAGACAGGGCAAAAATCCAGCACTCCCGCCGCCCC
            CCAACAAGGGGACACCTAATGGCTGTGGCTTCCACCTCTACCTCGGATGGGATGCTGACCTTGGACTTGA
            TCCAAGAGGAAGACCCTTCCCCTGAGGAACCAACCTCTTGTGCTGAGAGCTTTCGGGTTGACCTGGACAA
            GTCTGTGGCCCAGCTGGCAGGGAGCCGGCGGAGAGCGGACTCAGACCGCATCCAGCCCTCCGCAGACCGG
            GCAAGCAGTCTCTCCCGACCTTGGGAAAAAACAGACAAAGGGGCCACCTACACCCCCCAGGCACCCAAGA
            AGTTGACGCCCACAGAGAAAGGCCGCTGCGCCTCCCTGGAGGAGATCCTATCTCAGCGGGATGCTGCCTC
            TGCCCGCACCCTCCAGCTGCGGGCTGAGGAACCCCCAACCCCTGCCCTCCCCAACCCGGGGCAGCTGTCC
            CGGATCCAGGACCTGGTAGCAAGGAAACTGGAGGAGACTCAGGAGCTTCTGGCAGAGGTTCAGGGACTGG
            GAGATGGGAAGCGAAAGGCCAAGGACCCCCCTCGGTCTCCGCCGGATTCTGAGTCAGAGCAGCTGCTGCT
            GGAGACGGAACGGCTGCTGGGAGAGGCATCATCGAATTGGAGCCAGGCAAAGAGGGTGCTGCAGGAGGTC
            AGGGAGCTGAGAGACCTGTACAGACAGATGGACCTGCAGACCCCGGACTCCCACCTCAGACAGACCACCC
            CGCACAGTCAGTACCGGAAGAGCCTGATGTGAGGGCAGGGTGGGGTCTGGAACTTGTCGGGTTGGACAGA
            CTCTTATCTCCGTGTTGCTGGATAAAGCTTTTTTATTTACCTCAATCAAAAAAAGAAAACAAAAATGAAC
            TCATTGCTCTTGCTGATGCCTGACCCCACTACAACCCTTATTGCCCCACCTACTTTCCATATGCCCCTCG
            TATGCCCCTCAGGTTTGAGGAAGTGACCCCGCAGCAGTAGCAGGAAGTTTTTACCCAGCCAGAGAGAGAG
            AAGGCACGGTAAAGACACAGTCTGACCACTCCACACACCGCCCGCCCCCAAGACGGCACAGGGAGTCCAC
            TGCTGCTCCCAAGGATACAGTGGGCTTCTAAGCTTAGAGCGGGAGGGGGATGAGGATGTTTTCTGTTATG
            TCCCACCCCAGGCCTTCAGTTTGAGGGTGAAGTTTCAGCTGCCCAACTCTAGTTGTAGGGATGTGGAGGC
            CAGTGTCACCTGTCCGTGCACATGGAAGTGAAATTTATCCCAGCCCTGAGGAGGATTTGTGGAATTAAAA
            TCTCCCCAGCCAGA
            """
}


# ----------------------------
# Transcription tests
# ----------------------------

def test_transcribe_dna():
    """
    Test that a valid DNA sequence is correctly transcribed to RNA.

    Key learning points:
    - Input contains whitespace → function should clean it
    - T (thymine) should be replaced with U (uracil)
    - Output should be lowercase RNA
    """

    transcribed_dna = sequence_manipulation.transcribe(sequences["dna"])

    # Construct expected result:
    # 1. Replace T with U
    # 2. Convert to lowercase
    # 3. Remove whitespace
    transcribed_sequence = "".join(
        sequences["dna"].replace("T", "U").lower().split()
    )

    assert transcribed_dna == transcribed_sequence


def test_transcribe_rna():
    """
    Test that transcribing RNA raises an error.

    Key learning point:
    - The function expects DNA (with T), not RNA (with U)
    - Good validation should reject incorrect biological input
    """

    transcribed_dna = sequence_manipulation.transcribe(sequences["dna"])

    # Attempting to transcribe RNA again should fail
    with pytest.raises(SequenceError):
        sequence_manipulation.transcribe(transcribed_dna)


# ----------------------------
# is_dna validation tests
# ----------------------------

def test_is_dna_valid():
    """
    Test that a valid DNA sequence passes validation.

    We reuse the provided sequence and clean it first,
    because validation requires:
    - No whitespace
    - Uppercase only
    """

    clean_dna = "".join(sequences["dna"].split())

    assert sequence_manipulation.is_dna(clean_dna) is True


def test_is_dna_lowercase_fails():
    """
    Test that lowercase DNA sequences fail validation.

    Key learning point:
    - The function enforces uppercase (IUPAC convention)
    """

    clean_dna = "".join(sequences["dna"].split()).lower()

    with pytest.raises(SequenceError):
        sequence_manipulation.is_dna(clean_dna)


def test_is_dna_invalid_character():
    """
    Test that invalid characters are detected.

    We introduce an artificial mutation (X),
    which is not a valid DNA base.
    """

    clean_dna = "".join(sequences["dna"].split())

    # Introduce an invalid base at the end
    invalid_dna = clean_dna[:-1] + "X"

    with pytest.raises(SequenceError):
        sequence_manipulation.is_dna(invalid_dna)


def test_is_dna_whitespace_fails():
    """
    Test that sequences with whitespace fail validation.

    Key learning point:
    - is_dna() does NOT clean input
    - cleaning is the responsibility of higher-level functions
    """

    with pytest.raises(SequenceError):
        sequence_manipulation.is_dna(sequences["dna"])
