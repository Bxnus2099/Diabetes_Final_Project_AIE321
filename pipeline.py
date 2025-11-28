import subprocess
import sys

def run_step(script_name):
    print(f"\n==============================")
    print(f"   RUNNING: {script_name}")
    print(f"==============================\n")

    result = subprocess.run([sys.executable, script_name])
    if result.returncode != 0:
        raise RuntimeError(f"❌ ERROR in {script_name}")

if __name__ == "__main__":
    try:
        print("\n🚀 STARTING FULL DATA PIPELINE...\n")

        # 1) ingest → load raw data
        run_step("ingest.py")

        # 2) transform → clean + aggregate
        run_step("transform.py")

        # 3) publish → upload to Google Sheets
        run_step("publish.py")

        print("\n🎉 ALL STEPS COMPLETED SUCCESSFULLY!\n")

    except Exception as e:
        print("\n❌ PIPELINE FAILED!")
        print(e)
