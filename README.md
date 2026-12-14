# Santa's workshop plan

---

## Decomposition

- Main
  - call display_menu()
  - take user's choice (ensure it's valid)
  - select correct function based on choice
- record_present(name, age, present, country)
  - concatenate parameters with explicit 'Requested' (delimit with ,)
  - write to file (Append. If no existing file?)
  - confirm with return 1 or 0. (Open file and check written before return?)
- display_requests()
  - read file
  - separate using readline(s)() remove \n
  - separate using split on ','
  - print each records neatly using string formatting as I go along
- find_child(child_name)
  - read each line to a file. append each value to a temporary list. name, present, request_status
  - linear search through list (one at a time) for correct child name convert to upper/lower
  - if found return present and request_status
  - else return False
  - Multiple presents should be encapsulated in "" (separate delimiter? '.')
- update_status(name, present_num)
  - 
