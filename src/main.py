from graph.langgraph_flow import build_graph
from tools.svg_utils import fix_svg_spacing

def main():
    graph = build_graph()
    user_input = input("Ask something: ")
    result = graph.invoke({"input": user_input})

    print("\n📘 Explanation:\n", result["output"])

    if result["svg"]:
        svg_fixed = fix_svg_spacing(result["svg"])
        print("\n🖼️ SVG Diagram:\n", svg_fixed)

        with open("output.svg", "w", encoding="utf-8") as f:
            f.write(svg_fixed)
        print("✅ Saved: output.svg")

if __name__ == "__main__":
    main()
