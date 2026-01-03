"""Test script for the todo application"""
import sys
from src.services.todo_service import TodoService
from src.models.todo import Todo

def test_todo_service():
    """Test TodoService functionality"""
    print("=" * 50)
    print("Testing Todo Application")
    print("=" * 50)

    service = TodoService()

    # Test 1: Add todos
    print("\n[Test 1] Adding todos...")
    success, msg, todo1 = service.add_todo("Buy groceries")
    print(f"  [OK] {msg}")
    assert success, "Failed to add first todo"
    assert todo1.id == 1, "First todo should have ID 1"

    success, msg, todo2 = service.add_todo("Finish report", "Complete quarterly sales analysis")
    print(f"  [OK] {msg}")
    assert success, "Failed to add second todo"
    assert todo2.id == 2, "Second todo should have ID 2"

    # Test 2: List todos
    print("\n[Test 2] Listing todos...")
    todos = service.get_all_todos()
    print(f"  [OK] Found {len(todos)} todos")
    assert len(todos) == 2, "Should have 2 todos"

    # Test 3: Complete a todo
    print("\n[Test 3] Completing todo...")
    success, msg = service.complete_todo(1)
    print(f"  [OK] {msg}")
    assert success, "Failed to complete todo"
    todo = service.get_todo(1)
    assert todo.completed, "Todo should be marked as complete"

    # Test 4: Idempotent completion
    print("\n[Test 4] Testing idempotent completion...")
    success, msg = service.complete_todo(1)
    print(f"  [OK] {msg}")
    assert success, "Idempotent completion should succeed"

    # Test 5: Update todo
    print("\n[Test 5] Updating todo...")
    success, msg = service.update_todo(2, "Finish Q4 report", "Due by end of month")
    print(f"  [OK] {msg}")
    assert success, "Failed to update todo"
    todo = service.get_todo(2)
    assert todo.title == "Finish Q4 report", "Title should be updated"
    assert todo.description == "Due by end of month", "Description should be updated"

    # Test 6: Delete todo
    print("\n[Test 6] Deleting todo...")
    success, msg = service.delete_todo(1)
    print(f"  [OK] {msg}")
    assert success, "Failed to delete todo"
    todos = service.get_all_todos()
    assert len(todos) == 1, "Should have 1 todo after deletion"

    # Test 7: Verify ID non-reuse
    print("\n[Test 7] Verifying ID non-reuse...")
    success, msg, todo3 = service.add_todo("Call dentist")
    print(f"  [OK] {msg}")
    assert todo3.id == 3, "New todo should have ID 3 (not 1)"

    # Test 8: Error handling - invalid ID
    print("\n[Test 8] Testing error handling...")
    success, msg = service.complete_todo(999)
    print(f"  [OK] Error handled: {msg}")
    assert not success, "Should fail for non-existent ID"

    # Test 9: Error handling - empty title
    success, msg, _ = service.add_todo("")
    print(f"  [OK] Error handled: {msg}")
    assert not success, "Should fail for empty title"

    # Test 10: Error handling - whitespace-only title
    success, msg, _ = service.add_todo("   ")
    print(f"  [OK] Error handled: {msg}")
    assert not success, "Should fail for whitespace-only title"

    print("\n" + "=" * 50)
    print("[SUCCESS] All tests passed!")
    print("=" * 50)
    return True

if __name__ == "__main__":
    try:
        test_todo_service()
        print("\n[READY] Todo Application is ready to use!")
        print("Run: python src/main.py")
        sys.exit(0)
    except AssertionError as e:
        print(f"\n[FAIL] Test failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\n[ERROR] Unexpected error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
