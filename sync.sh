set -e
cd ~/leetcode-solutions
if [ -n "$1" ]; then
  pbpaste | head -5
  read -p "Save this as $1? (y/n) " answer
  [ "$answer" = "y" ] || exit 1
  pbpaste > "$1"
  echo "Saved $1"
fi
git add -A
if git diff --cached --quiet; then
  echo "Nothing new to commit."
else
  git commit -m "${1:-Add LeetCode solutions}"
fi
git pull --rebase
git push
echo "Done."
