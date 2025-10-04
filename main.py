import argparse
import sys
import traceback

from agent.graph import agent


def main():
    parser = argparse.ArgumentParser(description="AI Software Developer - Generate code from natural language")
    parser.add_argument("--recursion-limit", "-r", type=int, default=100,
                        help="Recursion limit for processing (default: 100)")

    args = parser.parse_args()

    print("=" * 60)
    print("🤖 AI Software Developer")
    print("=" * 60)
    print("Enter your project description and I'll generate the code for you!")
    print()

    try:
        user_prompt = input("📝 Enter your project prompt: ")
        print()
        print("🚀 Starting development process...")
        print()

        result = agent.invoke(
            {"user_prompt": user_prompt},
            {"recursion_limit": args.recursion_limit}
        )

        print()
        print("=" * 60)
        print("✅ Development Complete!")
        print("=" * 60)
        print(f"📁 Generated files in: {result.get('output_dir', 'output/')}")
        print()

    except KeyboardInterrupt:
        print("\n\n⚠️  Operation cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print("\n\n❌ Error occurred:")
        traceback.print_exc()
        print(f"\nError: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
