# Exact finite checks for E_SP_STABILITY

Run `python3 -I check_stability.py` with NumPy installed; the exact primary-runtime command and versions are in clean_rerun.json. The script is the only file needed in an otherwise empty working directory. Compare stdout byte for byte with expected_output.json.

The program computes total variation from adjacent differences, the best constant from an actual sample median, and each two-half approximation by independently minimizing its two height costs. It then minimizes over all grid starts. For equal-cell functions, this covers every real start: within a cell-start interval, each fixed-height cost is affine, so its infimum over heights is concave and takes a minimum at an endpoint. Arithmetic for all assertions is integral; the separate selection example uses exact fractions.

The equality predicates implement the stated geometric classes independently from the distance computation. The four historical families contain663,138 profiles in total; the additional eight-cell ternary family has6,561 profiles and reproduces391circle and63interval equality cases. The sharper component-profile bound is checked as well. Controls reject the false unimodal-only circle classification, false monotone-only interval classification, a false3/16circle coefficient, and exchanging a minimum with the level integral. The window example yields7/10versus4/5.

These are finite controls. The complete BV statements, singular continuous derivatives, arbitrary level families and necessity of the classifications rest on the analytic proofs. This script makes no formal-verification claim. All historical reported families were recomputed in this audit; the original historical programs were not supplied.
