import sys
from drzewa import Tree, insert_bst, build_avl_from_sorted, inorder, preorder, postorder
from drzewa import find_min_max, remove, delete_all, dsw_rebalance, export_tikz

def print_help():
    print("===================================================================")
    print("| Help         Show help panel                                    |")
    print("| Print        Print the tree: In-order, Pre-order, Post-order    |")
    print("| Remove       Remove elements from the tree                      |")
    print("| Delete       Delete the whole tree                              |")
    print("| Export       Export the tree to tickzpicture                    |")
    print("| Rebalance    Rebalance the tree                                 |")
    print("| Exit         Exit the program                                   |")
    print("===================================================================")

def main():
    tree_type = "BST"
    args = sys.argv[1:]
    if "--tree" in args:
        if len(args) > 1:
            tree_type = args[1].upper()

    drzewko = Tree()
    
    
    print(f"=== Tryb: {tree_type} ===")
    line = input("insert> ").strip()
    
    if line:
        
        line = line.replace(',', ' ')
        values = []
        for part in line.split():
            if part.lstrip('-').isdigit():
                values.append(int(part))
        
        if tree_type == "BST":
            for val in values:
                drzewko.root = insert_bst(drzewko.root, val)
        elif tree_type == "AVL":
            unique_sorted = sorted(list(set(values)))
            drzewko.root = build_avl_from_sorted(unique_sorted)
    else:
        print("You didn't type any values.")

    while True:
        action_line = input("action> ").strip()
        
        if not action_line:
            continue
            
        parts = action_line.split()
        comm = parts[0].upper()
        
        if comm == "HELP":
            print_help()

        elif comm == "EXIT":
            print("Program quit.")
            break

        elif comm == "PRINT":
            print(f"In-order:   {', '.join(map(str, inorder(drzewko.root, [])))}")
            print(f"Pre-order:  {', '.join(map(str, preorder(drzewko.root, [])))}")
            print(f"Post-order: {', '.join(map(str, postorder(drzewko.root, [])))}")

        elif comm == "REMOVE":
            if len(parts) > 1:
                print(f"remove> {' '.join(parts[1:])}")
                for val_str in parts[1:]:
                    if val_str.isdigit():
                        drzewko.root = remove(drzewko.root, int(val_str))

        elif comm == "DELETE":
            print("action> Delete All")
            delete_all(drzewko.root)
            drzewko.root = None
            print("Tree removed")

        elif comm == "FINDMINMAX":
            if drzewko.root:
                minimum, maksimum = find_min_max(drzewko.root)
                print(f"Min: {minimum}")
                print(f"Max: {maksimum}")

        elif comm == "REBALANCE":
            if tree_type == "BST":
                dsw_rebalance(drzewko)

        elif comm == "EXPORT":
            tikz_code = export_tikz(drzewko.root)
            print("\\" + tikz_code + ";")

        else:
            print("Wpisz 'Help', aby zobaczyć listę komend.")


if __name__ == "__main__":
    main()