import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from ai_content_agent.graph import build_graph
from langgraph.types import Command

def main():
    print("🚀 Initializing AI Content Agent...")
    graph = build_graph()
    config = {"configurable": {"thread_id": "session-1"}}
    
    # Get base inputs
    base_topic = input("\n📝 Enter the base topic: ").strip()
    if not base_topic:
        print("❌ Error: Topic cannot be empty!")
        sys.exit(1)
    
    # NEW: Content amount
    print("\n📏 Select content length:")
    print("1. Low (~2000 words)")
    print("2. Mid (~4500 words)")
    print("3. High (~7000 words)")
    content_choice = input("Enter choice (1-3) [default: 2]: ").strip()
    content_map = {"1": "low", "2": "mid", "3": "high"}
    content_amount = content_map.get(content_choice, "mid")
    
    # NEW: Depth
    depth = input("\n📊 Enter depth (light/medium/deep) [default: medium]: ").lower().strip()
    if depth not in ["light", "medium", "deep"]:
        depth = "medium"
    
    # NEW: Math required
    math_input = input("\n🔢 Include math verification? (y/n) [default: y]: ").lower().strip()
    math_required = math_input != "n"
    
    # NEW: Paper count
    print("\n📚 Academic papers to include:")
    print("1. None (0 papers)")
    print("2. Some (2 papers)")
    print("3. Many (4 papers)")
    paper_choice = input("Enter choice (1-3) [default: 1]: ").strip()
    paper_map = {"1": 0, "2": 2, "3": 4}
    paper_count = paper_map.get(paper_choice, 0)
    
    initial_state = {
        "base_topic": base_topic,
        "depth_param": depth,
        "content_amount": content_amount,
        "math_required": math_required,
        "paper_count": paper_count,
        "review_passed": False
    }
    
    print("\n⏳ Starting graph execution...")
    response = graph.invoke(initial_state, config)
    
    # Handle interrupt for branch selection
    if "__interrupt__" in response:
        interrupt_data = response["__interrupt__"][0].value
        
        print("\n" + "="*60)
        print("🛑 PAUSED FOR ARTICLE SELECTION")
        print("="*60)
        print(f"\n{interrupt_data['message']}\n")
        
        for i, option in enumerate(interrupt_data['options'], 1):
            print(f"{i}. {option}")
            print()
        
        print("="*60)
        choice_idx = int(input("\nSelect article number (1-10): ")) - 1
        
        if 0 <= choice_idx < len(interrupt_data['raw_options']):
            selected_branch = interrupt_data['raw_options'][choice_idx]
        else:
            print("❌ Invalid selection!")
            sys.exit(1)
        
        print(f"\n✅ Resuming with: {selected_branch}\n")
        final_response = graph.invoke(Command(resume=selected_branch), config)
        
        # Display final output
        print("\n" + "="*60)
        print("🎉 FINAL GENERATED CONTENT")
        print("="*60)
        print(final_response.get("final_output", "No output generated."))
        
        docx_path = final_response.get("docx_path")
        if docx_path:
            print(f"\n📄 DOCUMENT SAVED:")
            print(f"👉 {os.path.abspath(docx_path)}")
            
        print("\n🖼️ Image Prompt Used:")
        print(final_response.get("image_prompt", "None"))
        print("="*60)
        
        # NEW: Rewrite option
        while True:
            rewrite_choice = input("\n🔄 Would you like to regenerate this article? (y/n): ").lower().strip()
            if rewrite_choice == "y":
                print("\n⏳ Regenerating article...")
                # Reset review_passed to trigger rewrite
                rewrite_state = {**final_response, "review_passed": False, "review_feedback": "User requested regeneration"}
                final_response = graph.invoke(rewrite_state, config)
                
                print("\n" + "="*60)
                print("🎉 REGENERATED CONTENT")
                print("="*60)
                print(final_response.get("final_output", "No output generated."))
                
                docx_path = final_response.get("docx_path")
                if docx_path:
                    print(f"\n📄 DOCUMENT SAVED:")
                    print(f"👉 {os.path.abspath(docx_path)}")
                print("="*60)
            else:
                break
    else:
        print("Graph finished without interrupt.")

if __name__ == "__main__":
    main()