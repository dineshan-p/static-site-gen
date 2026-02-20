import os, sys, shutil

from generate_page import generate_page, copy_content_recursive, generate_pages_recursive

dir_path_static = "./static"
dir_path_docs = "./docs"
dir_path_content = "./content"
template_path = "./template.html"

if (len(sys.argv) > 1):
    base_path = sys.argv[1]
else:
    base_path = "/"

def main():
    print("Deleting docs directory...")
    if os.path.exists(dir_path_docs):
        shutil.rmtree(dir_path_docs)

    print("Copying static files to docs directory...")
    copy_content_recursive(dir_path_static, dir_path_docs)
    print("Generating pages...")
    generate_pages_recursive(dir_path_content, template_path, dir_path_docs, base_path)

if __name__ == "__main__":
    main()