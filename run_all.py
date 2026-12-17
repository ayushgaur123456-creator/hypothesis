"""Teeno tests ek saath chalao aur outputs/ folder me save karo."""
import contextlib, io, os
import z_test, t_test, f_test

os.makedirs("outputs", exist_ok=True)

def run(name, funcs):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        for f in funcs:
            f()
    text = buf.getvalue()
    print(text)
    with open(f"outputs/{name}_output.txt", "w", encoding="utf-8") as fh:
        fh.write(text)

run("z_test", [z_test.one_sample_z_test, z_test.two_sample_z_test])
run("t_test", [t_test.one_sample_t_test, t_test.independent_t_test, t_test.paired_t_test])
run("f_test", [f_test.variance_f_test, f_test.anova_f_test])
print("Outputs 'outputs/' folder me save ho gaye.")
