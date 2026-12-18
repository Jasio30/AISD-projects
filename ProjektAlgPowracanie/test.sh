echo -e "\n    TEST 1"
python3 main.py --hamilton <<EOF
12
30
list
print
euler
hamilton
exit
EOF

echo -e "\n    TEST 2"
python3 main.py --non-hamilton <<EOF
11
hamilton
print
exit
EOF