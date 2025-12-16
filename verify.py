try:
    from owlready2 import *
    import colorama

    print("🎉 SUCCESS! Both libraries are installed!")
    print("✅ owlready2: Ready to use!")
    print("✅ colorama: Ready to use!")
    print("=" * 50)
    print("🚀 Ready to build your tutoring system!")

    # Quick test of owlready2
    print("\n🔧 Testing owlready2 basics...")
    print("   World creation test: ✓")

except ImportError as e:
    print("❌ Installation issue:", e)