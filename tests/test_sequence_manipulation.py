"""
Run tests with
pytest \
    --cov=SeqKitSTP \
    --cov-report=term-missing:skip-covered \
    --cov-report=html \
    -v
to generate html reports and missing lines tables
"""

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
            """,
    "protein" : """
             MMKKNNSAKRGPQDGNQQPAPPEKVGWVRKFCGKGIFREIWKNR
             YVVLKGDQLYISEKEVKDEKNIQEVFDLSDYEKCEELRKSKSRSKKNHSKFTLAHSKQ
             PGNTAPNLIFLAVSPEEKESWINALNSAITRAKNRILDEVTVEEDSYLAHPTRDRAKI
             QHSRRPPTRGHLMAVASTSTSDGMLTLDLIQEEDPSPEEPTSCAESFRVDLDKSVAQL
             AGSRRRADSDRIQPSADRASSLSRPWEKTDKGATYTPQAPKKLTPTEKGRCASLEEIL
             SQRDAASARTLQLRAEEPPTPALPNPGQLSRIQDLVARKLEETQELLAEVQGLGDGKR
             KAKDPPRSPPDSESEQLLLETERLLGEASSNWSQAKRVLQEVRELRDLYRQMDLQTPD
             SHLRQTTPHSQYRKSLM*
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

# ----------------------------
# Translation test (real CDS via start_position)
# ----------------------------

def test_translate_cds_refseq():
    """
    Test translation using CDS start position (no slicing).

    Key learning points:
    - The translation function uses start_position (1-based)
    - We do NOT trim the sequence manually
    - Translation begins at the CDS start site
    """

    # Transcribe whole transcript
    rna = sequence_manipulation.transcribe(sequences["dna"])

    # CDS start position from annotation (1-based)
    cds_start = 343

    # Translate starting at CDS
    protein = sequence_manipulation.translate(rna, start_position=cds_start)

    # Clean expected protein
    expected_protein = "".join(sequences["protein"].split())

    assert protein == expected_protein

# ----------------------------
# Translation exception tests
# ----------------------------

def test_translate_invalid_start_codon():
    """
    Test that translation fails if the sequence does not start
    at a valid start codon.

    Key learning point:
    - Translation must begin with a biologically valid start codon
    """

    rna = sequence_manipulation.transcribe(sequences["dna"])

    # Position 1 is not a valid CDS start for this transcript
    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna, start_position=1)


def test_translate_invalid_rna_uppercase():
    """
    Test that uppercase RNA is rejected.

    Key learning point:
    - RNA sequences must be lowercase (module convention)
    """

    rna = sequence_manipulation.transcribe(sequences["dna"]).upper()

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna)


def test_translate_invalid_rna_base():
    """
    Test that invalid RNA bases are detected.

    Key learning point:
    - Only a, u, g, c are valid RNA bases
    """

    rna = sequence_manipulation.transcribe(sequences["dna"])

    # Introduce an invalid base
    invalid_rna = rna[:-1] + "x"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(invalid_rna)


def test_translate_unknown_codon():
    """
    Test that unknown codons (correct length but not in the genetic code)
    raise an error.

    Key learning point:
    - Codons must map to a valid amino acid
    """

    rna = "augxxx"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna)


def test_translate_unresolvable_incomplete_codon():
    """
    Test that incomplete codons which cannot be biologically resolved
    raise an exception.

    Key learning point:
    - Only specific incomplete stop codons (ua, ug) may be rescued
    - All other incomplete codons are invalid in curated sequences
    """

    rna = "auguc"  # 'uc' is not a valid stop fragment

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna)


def test_translate_sequence_too_short():
    """
    Test that sequences shorter than one codon fail.

    Key learning point:
    - Translation requires at least one full codon
    """

    rna = "au"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna)


def test_translate_invalid_polyA_completion():
    """
    Test that polyadenylation does not rescue invalid codons.

    Key learning point:
    - Only 'ua' and 'ug' are valid incomplete stop codons
    """

    rna = "auguc"  # Not a valid candidate for poly(A) rescue

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna)


def test_translate_selenocysteine_does_not_bypass_validation():
    """
    Test that enabling selenocysteine does not allow invalid codons.

    Key learning point:
    - Modified translation still enforces strict validation rules
    """

    rna = "augxxx"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna, modified_aa="Sec")


# ----------------------------
# Translation test (selenoprotein: SELENON)
# ----------------------------

def test_translate_selenoprotein_refseq():
    """
    Test translation of a known human selenoprotein (SELENON).

    Reference:
    https://www.ncbi.nlm.nih.gov/nuccore/NM_206926.2

    Key learning points:
    - CDS starts at position 39 (1-based)
    - Translation must begin at correct biological coordinate
    - UGA can encode selenocysteine (U) when enabled
    """

    dna = """
    GCTTCCCGGGCCGCCGGCAGCCGCCGCCAGCCGCAGCCATGGGCCGGGCCCGGCCGGGCCAACGCGGGCC
    GCCCAGCCCCGGCCCCGCCGCGCAGCCTCCCGCGCCACCGCGCCGCCGCGCCCGTTCCCTGGCGCTGCTC
    GGAGCCCTGCTGGCCGCCGCCGCTGCCGCCGCCGTCCGGGTCTGCGCCCGCCACGCCGAGGCCCAGGCGG
    CCGCGCGGCAGGAACTGGCGCTGAAGACCCTGGGGACAGATGGCCTTTTTCTCTTTTCCTCCTTGGACAC
    TGACGGGGATATGTACATCAGCCCTGAGGAGTTCAAACCCATTGCTGAGAAGCTAACAGGGTCAACTCCC
    GCGGCCAGCTGCGAGGAGGAGGAGTTGCCCCCTGACCCTAGCGAGGAGACGCTCACCATAGAAGCCCGAT
    TCCAGCCTCTGCTCCCGGAGACCATGACCAAGAGCAAAGATGGCTTCCTAGGGGTCTCCCGCCTCGCCCT
    GTCCGGCCTCCGAAACTGGACAGCCGCCGCCTCACCAAGTGCAGTGTTTGCCACCCGCCACTTCCAGCCC
    TTCCTTCCCCCGCCAGGCCAGGAGCTGGGTGAGCCCTGGTGGATCATCCCCAGTGAGCTGAGCATGTTCA
    CTGGCTACCTGTCCAACAACCGCTTCTATCCACCGCCGCCCAAGGGCAAGGAGGTCATCATCCACCGGCT
    CCTGAGCATGTTCCACCCTCGGCCCTTTGTGAAGACCCGCTTTGCCCCTCAGGGAGCTGTGGCCTGCCTG
    ACTGCCATCAGCGACTTCTACTACACTGTGATGTTCCGGATCCATGCCGAGTTCCAGCTCAGTGAGCCGC
    CCGACTTCCCCTTTTGGTTCTCCCCTGCTCAGTTCACCGGCCACATCATCCTCTCCAAAGACGCCACCCA
    CGTCCGCGACTTCCGGCTCTTCGTGCCCAACCACAGGTCTCTGAATGTGGACATGGAGTGGCTTTACGGG
    GCCAGTGAAAGCAGCAACATGGAGGTGGACATCGGCTACATACCCCAGATGGAGCTGGAGGCCACGGGCC
    CCTCTGTGCCCTCCGTGATCCTGGATGAGGATGGCAGCATGATCGACAGCCACCTGCCTTCAGGGGAGCC
    CCTGCAGTTTGTGTTTGAGGAGATCAAGTGGCAGCAGGAGCTGAGCTGGGAGGAGGCTGCCCGGCGCCTG
    GAGGTGGCCATGTACCCCTTCAAGAAGGTCTCCTACTTGCCGTTCACTGAGGCCTTCGACCGAGCCAAGG
    CTGAGAACAAGCTGGTGCACTCAATCCTGCTGTGGGGGGCCCTGGATGACCAGTCCTGCTGAGGTTCAGG
    GCGGACTCTCCGGGAGACTGTCCTGGAAAGTTCGCCCATCCTCACCCTGCTCAACGAGAGCTTCATCAGC
    ACCTGGTCCCTGGTGAAGGAGCTGGAGGAACTGCAGAACAACCAGGAGAACTCGTCCCACCAGAAGCTGG
    CTGGCCTGCACCTGGAGAAGTACAGCTTCCCCGTGGAGATGATGATCTGCCTGCCCAATGGCACCGTGGT
    CCATCACATCAATGCCAACTACTTCTTGGACATCACCTCCGTGAAGCCCGAGGAAATCGAGAGCAATCTC
    TTCAGCTTCTCATCCACCTTTGAAGACCCGTCCACGGCCACCTACATGCAGTTCCTGAAGGAGGGACTCC
    GGCGTGGCCTGCCCCTCCTCCAGCCCTAGAGTGCCTGGACGGGATCTGATGCACAGGCCCCCACGCCTCA
    GAGCCAGAGTGGTCCTCAGCCCATTTCAGACTGCAGATGCCGCCCACTCCCACCCCACTCCTAGGCTGCC
    TTGGAGGGTACAAGATCCACTGAGGGTGGCCACCACAGCCTTGGCTCCATGGTGGCGGGTAGACAAGGGA
    TGCCTGGGCTGACTGGGCAGAGGAACCTCTAGCTCTGACTGTCACTCGGCTCTCCCTACCCATTTGGCTC
    TGGAAGCTGCTTGGCCCCCCCAGATCAGGGCCTGGGTGAACTCCCTGGACCTTTCCTAGCCAGCCGCACA
    GTCTAGGCCCTTGTGGGGTGAAGAATGGAGGGAGGAGCAGGCTAGGAAGACGGGGCCACCACCCTCTCCT
    TGCTTTCAGCCCTTCCCACAGGAAACATCAAGAAGCCCCAGCCAGGAGGGGCCAGGCTGCCAAGGCGGCT
    CCCCTGTTTATCTAGAGCCTTCGTTCCTGGCCATACCCCGGACTGCCCTCCTGTGCCTGATGTCCCCAGC
    TGGGGTCAGTCTCAACAGGAGCCAGTCTTCTGGAGCCTCTGGGCAGAACCCTCCATCAGAGTGGAAATCA
    GACGGGACCCCCTGCAGCTTCCCTGACCACGCCACTGACCAGCTATCTGGGGAAGTTTACTGTGAAGGGG
    TTTCTGCCTTTAGCAATGGGGTTCACTAAGGGGGTTCCCGAGGCCCAGGGCCAAGGCACTCCCACCGCCT
    ACCTTAGCACAGGGTCTCTGCAGGACTGCGGGAGCCAGCGCTCCTGCCGCCCCTCTTGCCCCTCAGACCT
    TGCATCCACAGAAGCACAACCCAGCCAAACACCACAGCCTTCTCCAGAGCCGGCACTGTCCCGGCAACCA
    GGGGTGCCCCAGGCTAGCTCTTCTACCTCTGGGGCACCACGGACTCCCCTTGGCCACTCTTGGGACTTTG
    GTCCACGTCCTGAGCCACTGACCACGGCCAGTCTCTCTTTTTATATGTGCAGAAAAGTGTTTTTACACAA
    ACTTTCTCATGGTTTGTAGGTATTTTTTTATAACCCCAGTGCTGAGGAGAAAGGAGGGGCAGTGGCTTCC
    CCGGCAGCAGCCCCATGATGGCTGAATCCGAAATCCTCGATGGGTCCAGCTTGATGTCTTTGCAGCTGCA
    CCTATGGGAAGAAGTAGTCCTCTCTTCCTTCTCCTCTTCAGCTTTTTAAAAACAGTCCTCAGAGGATCCA
    TGATCCCCAGCACTGTCCCATCCTCCACAAAGGCCCACAGGCATGCCTGTACTCTCTTTCATTAAGGTCT
    TGAAGTCAGGCTGCCCCCTCCCCAGCCCCCAGTTCTCTCCCCACCCCCTCACCCCACCCGGGGCTCACTC
    AGCCTGGCAGAGGAAGAAGGAAGGCAGACATCTCCGCAGCCACTCCTGGGCCTTTTATGTGCCGAGTTAC
    CCCACTTGCCTTGGGCGTGTCCACTGAGCCTTCCCCAGCCAGTCTTGTTCTCAATTTTGTTTTGTTTTGT
    TTTGAGACGGAGTCTTGCTCTGTCACCCAGGCTGGAGTGCTATGGCTCGATCTTGGCTCACTGCAACCTC
    CACCTCCCAGGTTCAAGCAATTCTCTTGCCTCAGCCTCCCGAGTAGCTGGGATTACAGGTGCATGCCACC
    ATGGCTGGCTAATTTTTGTATTTTTAGTAGAGATGGGGTTTCACCATATTGGTCAGGCTGATCTGGAACT
    TCTGACCTCAGGTGATCCACCTGCCTCAGCCTCCCAAAGTGCTGGGATTACAGGCGTGAGCAATCGTGCC
    CAGCCTTGTTCTTAATTTTGTATCATCCAGTCATCGCTAATATTACACGCACCTTCTCACTTAATCCTCA
    CGACAAGCCTGTGAGGCAGATGCTCATTGTTCCCATCTTGATGAAACTTGAGTCTCAGGGAAGTGAAGTG
    ACTTGCCCAGGGTCACTCAGGTAGAGTTGAGATTCAAACCCACATGTGGCTCCAAAGTCTGCATCTGGAT
    TTGGGGGTGTTTTTTGGCATGGCACCCTCACCTCTCTCCCTGCCTGTTTTCCCCAAAGTGGAAAGGAAGG
    CCTTTCAAACCAGAGTGTCTCACTCCCCTCTGACCTCCAGACCAGATGGGGCATGAGCCAGCCAGCTCAG
    CCAGGCTCCCTGTGTCCTGGGAGGAAGTGTCCCCATCCCCCATGCCCCTTATGGGGAGGGAGGGCGTCTG
    ATGCTCTCTCTCTGCCTCCCCCCCCATCCTGTCAGGCACAGGTGACGGGGGCAGCCCATGCGAGCCCTTC
    TCCTGCTGCTCTGGGAGGGCCAGTTCCACATTGAGCCAGCCTGGTCCCATGGAAAATGATGGCCTGGGCT
    TTCTGAGGCCTTATCTGATGCCTCTGCAGTTCATGTCCCCCACCAGGCCTCGAGGCTCAGGGTGGGAGAG
    GGCCCCGGGCTGCCCTGTCACTCCTCTAACACTTCCCTCCCCTGTCCCCAACATGCCCTGTAATAAAATT
    AGAGAAGACTAA
    """

    protein = """
     MGRARPGQRGPPSPGPAAQPPAPPRRRARSLALLGALLAAAAAA
     AVRVCARHAEAQAAARQELALKTLGTDGLFLFSSLDTDGDMYISPEEFKPIAEKLTGS
     TPAASCEEEELPPDPSEETLTIEARFQPLLPETMTKSKDGFLGVSRLALSGLRNWTAA
     ASPSAVFATRHFQPFLPPPGQELGEPWWIIPSELSMFTGYLSNNRFYPPPPKGKEVII
     HRLLSMFHPRPFVKTRFAPQGAVACLTAISDFYYTVMFRIHAEFQLSEPPDFPFWFSP
     AQFTGHIILSKDATHVRDFRLFVPNHRSLNVDMEWLYGASESSNMEVDIGYIPQMELE
     ATGPSVPSVILDEDGSMIDSHLPSGEPLQFVFEEIKWQQELSWEEAARRLEVAMYPFK
     KVSYLPFTEAFDRAKAENKLVHSILLWGALDDQSCUGSGRTLRETVLESSPILTLLNE
     SFISTWSLVKELEELQNNQENSSHQKLAGLHLEKYSFPVEMMICLPNGTVVHHINANY
     FLDITSVKPEEIESNLFSFSSTFEDPSTATYMQFLKEGLRRGLPLLQP*
    """

    # Expected protein shortened for brevity here — keep yours EXACT
    expected_protein = "".join(protein.split())

    rna = sequence_manipulation.transcribe(dna)

    translated_protein = sequence_manipulation.translate(rna, start_position=39, modified_aa="Sec")

    assert translated_protein == expected_protein

# ----------------------------
# Translation test (RefSeq incomplete stop: TMEM247)
# ----------------------------

def test_translate_refseq_incomplete_stop_tmem247():
    """
    Test translation of a real RefSeq transcript with an incomplete stop codon.

    Reference:
    https://www.ncbi.nlm.nih.gov/nuccore/NM_001424184.1

    Gene:
    Homo sapiens transmembrane protein 247 (TMEM247)

    CDS coordinates:
    22..680 (1-based)

    Key learning points:
    - Not all CDS regions end with a fully encoded stop codon in DNA
    - Some RefSeq transcripts terminate with an incomplete codon (T / TA)
    - Polyadenylation completes the stop codon (→ UAA)
    - Translation logic must correctly handle incomplete terminal codons
    - This is a real counterexample to "CDS always encodes full stop"
    """

    dna = """
    GGCAGCGTTCTGGTTTTCTGGATGGCAGCAGAGGACAGGGAGATGATGGAAGCCCGGGGTGCGGGAGAAA
    GTTGCCCGACCTTCCCCAAGATGGTGCCTGGTGACTCCAAGTCTGAAGGGAAGCCAAGGGCTTATCTGGA
    GGCAGAGTCCCAGAAGCCAGACTCCTCCTATGACTACTTGGAAGAGATGGAAGCTTGTGAGGACGGAGGC
    TGCCAAGGGCCGCTTAAATCGCTGTCCCCCAAGTCCTGCCGTGCTACCAAAGGCCAGGCTGGCGACGGAC
    CCAAACCCGCAGAGCTGCCCCCGACCCCTGGGACTGAGCGCAATCCCGAGATGGAGCTGGAGAAGGTGCG
    CATGGAGTTCGAGCTCACGCGGCTCAAGTACCTGCATGAGAAGAACCAGCGGCAGCGGCAGCACGAGGTG
    GTGATGGAGCAGCTGCAGCGGGAGCGGCAGCACGAGGTGGTGATGGAGCAGCTGCAGCAAGAGGCGGCGC
    CCCGCCTGTTTTCAGGAGGCCTCCAGAACTTCCTGCTGCCCCAGAACCAGTTTGCCATGTTCCTGTACTG
    CTTCATCTTCATTCACATCATCTATGTCACCAAGGAGATGGTCTTCTTTCTCTTCGCCAAGCACTACCTA
    TTCTGCATTGCAGCCATTTTGCTCTGTTTGATTAAAACTTTCTGGTCATA
    """

    protein = """
    MAAEDREMMEARGAGESCPTFPKMVPGDSKSEGKPRAYLEAESQ
    KPDSSYDYLEEMEACEDGGCQGPLKSLSPKSCRATKGQAGDGPKPAELPPTPGTERNP
    EMELEKVRMEFELTRLKYLHEKNQRQRQHEVVMEQLQRERQHEVVMEQLQQEAAPRLF
    SGGLQNFLLPQNQFAMFLYCFIFIHIIYVTKEMVFFLFAKHYLFCIAAILLCLIKTFW
    S*
    """

    expected_protein = "".join(protein.split())

    # Transcribe to RNA
    rna = sequence_manipulation.transcribe(dna)

    # Translate using correct CDS start
    translated_protein = sequence_manipulation.translate(
        rna,
        start_position=22
    )

    assert translated_protein == expected_protein


# ----------------------------
# Translation test (RefSeq non-canonical start context: PTEN variant 2)
# ----------------------------

def test_translate_refseq_pten_variant2():
    """
    Test translation of human PTEN transcript variant 2.

    Reference:
    https://www.ncbi.nlm.nih.gov/nuccore/NM_001304717.5

    Gene:
    Homo sapiens phosphatase and tensin homolog (PTEN)

    CDS coordinates:
    326..2056 (1-based)

    Key learning points:
    - Translation does not necessarily begin at the first AUG in the transcript
    - The CDS start must be explicitly respected (annotation-driven, not inferred)
    - The first amino acid is determined by the codon at CDS start (not forced to M)
    - Real RefSeq proteins may not begin with methionine
    - Assumptions about start codons will break on real data
    """

    dna = """
    GTTCTCTCCTCTCGGAAGCTGCAGCCATGATGGAAGTTTGAGAGTTGAGCCGCTGTGAGGCGAGGCCGGG
    CTCAGGCGAGGGAGATGAGAGACGGCGGCGGCCGCGGCCCGGAGCCCCTCTCAGCGCCTGTGAGCAGCCG
    CGGGGGCAGCGCCCTCGGGGAGCCGGCCGGCCTGCGGCGGCGGCAGCGGCGGCGTTTCTCGCCTCCTCTT
    CGTCTTTTCTAACCGTGCAGCCTCTTCCTCGGCTTCTCCTGAAAGGGAAGGTGGAAGCCGTGGGCTCGGG
    CGGGAGCCGGCTGAGGCGCGGCGGCGGCGGCGGCACCTCCCGCTCCTGGAGCGGGGGGGAGAAGCGGCGG
    CGGCGGCGGCCGCGGCGGCTGCAGCTCCAGGGAGGGGGTCTGAGTCGCCTGTCACCATTTCCAGGGCTGG
    GAACGCCGGAGAGTTGGTCTCTCCCCTTCTACTGCCTCCAACACGGCGGCGGCGGCGGCGGCACATCCAG
    GGACCCGGGCCGGTTTTAAACCTCCCGTCCGCCGCCGCCGCACCCCCCGTGGCCCGGGCTCCGGAGGCCG
    CCGGCGGAGGCAGCCGTTCGGAGGATTATTCGTCTTCTCCCCATTCCGCTGCCGCCGCTGCCAGGCCTCT
    GGCTGCTGAGGAGAAGCAGGCCCAGTCGCTGCAACCATCCAGCAGCCGCCGCAGCAGCCATTACCCGGCT
    GCGGTCCAGAGCCAAGCGGCGGCAGAGCGAGGGGCATCAGCTACCGCCAAGTCCAGAGCCATTTCCATCC
    TGCAGAAGAAGCCCCGCCACCAGCAGCTTCTGCCATCTCTCTCCTCCTTTTTCTTCAGCCACAGGCTCCC
    AGACATGACAGCCATCATCAAAGAGATCGTTAGCAGAAACAAAAGGAGATATCAAGAGGATGGATTCGAC
    TTAGACTTGACCTATATTTATCCAAACATTATTGCTATGGGATTTCCTGCAGAAAGACTTGAAGGCGTAT
    ACAGGAACAATATTGATGATGTAGTAAGGTTTTTGGATTCAAAGCATAAAAACCATTACAAGATATACAA
    TCTTTGTGCTGAAAGACATTATGACACCGCCAAATTTAATTGCAGAGTTGCACAATATCCTTTTGAAGAC
    CATAACCCACCACAGCTAGAACTTATCAAACCCTTTTGTGAAGATCTTGACCAATGGCTAAGTGAAGATG
    ACAATCATGTTGCAGCAATTCACTGTAAAGCTGGAAAGGGACGAACTGGTGTAATGATATGTGCATATTT
    ATTACATCGGGGCAAATTTTTAAAGGCACAAGAGGCCCTAGATTTCTATGGGGAAGTAAGGACCAGAGAC
    AAAAAGGGAGTAACTATTCCCAGTCAGAGGCGCTATGTGTATTATTATAGCTACCTGTTAAAGAATCATC
    TGGATTATAGACCAGTGGCACTGTTGTTTCACAAGATGATGTTTGAAACTATTCCAATGTTCAGTGGCGG
    AACTTGCAATCCTCAGTTTGTGGTCTGCCAGCTAAAGGTGAAGATATATTCCTCCAATTCAGGACCCACA
    CGACGGGAAGACAAGTTCATGTACTTTGAGTTCCCTCAGCCGTTACCTGTGTGTGGTGATATCAAAGTAG
    AGTTCTTCCACAAACAGAACAAGATGCTAAAAAAGGACAAAATGTTTCACTTTTGGGTAAATACATTCTT
    CATACCAGGACCAGAGGAAACCTCAGAAAAAGTAGAAAATGGAAGTCTATGTGATCAAGAAATCGATAGC
    ATTTGCAGTATAGAGCGTGCAGATAATGACAAGGAATATCTAGTACTTACTTTAACAAAAAATGATCTTG
    ACAAAGCAAATAAAGACAAAGCCAACCGATACTTTTCTCCAAATTTTAAGGTGAAGCTGTACTTCACAAA
    AACAGTAGAGGAGCCGTCAAATCCAGAGGCTAGCAGTTCAACTTCTGTAACACCAGATGTTAGTGACAAT
    GAACCTGATCATTATAGATATTCTGACACCACTGACTCTGATCCAGAGAATGAACCTTTTGATGAAGATC
    AGCATACACAAATTACAAAAGTCTGAATTTTTTTTTATCAAGAGGGATAAAACACCATGAAAATAAACTT
    GAATAAACTGAAAATGGACCTTTTTTTTTTTAAT
    """

    protein = """
    LERGGEAAAAAAAAAAAPGRGSESPVTISRAGNAGELVSPLLLP
    PTRRRRRRHIQGPGPVLNLPSAAAAPPVARAPEAAGGGSRSEDYSSSPHSAAAAARPL
    AAEEKQAQSLQPSSSRRSSHYPAAVQSQAAAERGASATAKSRAISILQKKPRHQQLLP
    SLSSFFFSHRLPDMTAIIKEIVSRNKRRYQEDGFDLDLTYIYPNIIAMGFPAERLEGV
    YRNNIDDVVRFLDSKHKNHYKIYNLCAERHYDTAKFNCRVAQYPFEDHNPPQLELIKP
    FCEDLDQWLSEDDNHVAAIHCKAGKGRTGVMICAYLLHRGKFLKAQEALDFYGEVRTR
    DKKGVTIPSQRRYVYYYSYLLKNHLDYRPVALLFHKMMFETIPMFSGGTCNPQFVVCQ
    LKVKIYSSNSGPTRREDKFMYFEFPQPLPVCGDIKVEFFHKQNKMLKKDKMFHFWVNT
    FFIPGPEETSEKVENGSLCDQEIDSICSIERADNDKEYLVLTLTKNDLDKANKDKANR
    YFSPNFKVKLYFTKTVEEPSNPEASSSTSVTPDVSDNEPDHYRYSDTTDSDPENEPFD
    EDQHTQITKV*
    """

    expected_protein = "".join(protein.split())

    rna = sequence_manipulation.transcribe(dna)

    translated_protein = sequence_manipulation.translate(
        rna,
        start_position=326
    )

    assert translated_protein == expected_protein


# ----------------------------
# Additional robustness tests
# ----------------------------

def test_translate_internal_stop():
    """
    Test that translation stops at the first stop codon encountered.

    Key learning point:
    - Translation must terminate immediately at stop codon
    """

    rna = "auggaauaggcc"

    protein = sequence_manipulation.translate(rna, start_position=1)

    assert protein == "ME*"


def test_translate_frame_shift():
    """
    Frame shift should fail because it produces invalid start codon.
    """

    rna = "auggaaaug"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna, start_position=2)


def test_multiple_stop_codons():
    """
    Ensure translation terminates at first stop codon only.
    """

    rna = "auggaauagugauaa"

    protein = sequence_manipulation.translate(rna, start_position=1)

    assert protein == "ME*"

def test_start_at_end_fails():
    """
    Valid start codon without termination should fail.

    Key learning point:
    - A biologically valid CDS must include a stop codon
    - Translation must terminate with '*'
    """

    rna = "cccccaug"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna, start_position=6)


def test_translate_mixed_case_rna():
    """
    Mixed-case RNA should fail validation.

    Key learning point:
    - Validation enforces strict lowercase RNA
    """

    with pytest.raises(SequenceError):
        sequence_manipulation.translate("auGgcc")


def test_trailing_sequence_after_stop_ignored():
    """
    Bases after stop codon should not be translated.
    """

    rna = "auggaauaggccccc"

    protein = sequence_manipulation.translate(rna, start_position=1)

    assert protein == "ME*"


def test_rare_start_codon():
    """
    Rare alternative start codons should be accepted.

    Key learning point:
    - CUG, etc. are valid human start codons
    """

    rna = "cuggaauaa"

    protein = sequence_manipulation.translate(rna, start_position=1)

    assert protein == "LE*"


def test_empty_sequence():
    """
    Empty RNA sequence should fail.
    """

    with pytest.raises(SequenceError):
        sequence_manipulation.translate("")


def test_translate_empty_peptide():
    """
    Test that translation producing no peptide raises an error.

    Key learning point:
    - A valid CDS must produce at least one amino acid
    """

    # Start position beyond sequence → empty translation region
    rna = "aug"

    with pytest.raises(SequenceError):
        sequence_manipulation.translate(rna, start_position=5)