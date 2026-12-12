fetched 2026-12-09 04:00  by the knowledge lane from https://pkg.go.dev/path/filepath  (the capture was committed 2026-12-07 with no fetch time recorded; the capture is truncated at 420 lines and the text it holds is unchanged; no class row anchors this capture)

[1] filepath package - path/filepath - Go Packages — pkg.go.dev (2026-11-10)
https://pkg.go.dev/path/filepath

filepath package - path/filepath - Go Packages

# filepath

 Published: Nov 10, 2026 License: BSD-3-Clause 

## Details

## Repository

## Links

## ![](https://pkg.go.dev/static/shared/icon/code_gm_grey_24dp.svg) Documentation ¶ 

Rendered for

### Overview ¶

Package filepath implements utility routines for manipulating filename paths in a way compatible with the target operating system-defined file paths. 

The filepath package uses either forward slashes or backslashes, depending on the operating system. To process paths such as URLs that always use forward slashes regardless of the operating system, see the path package. 

### Index ¶

- Constants
- Variables
- func Abs(path string) (string, error)
- func Base(path string) string
- func Clean(path string) string
- func Dir(path string) string
- func EvalSymlinks(path string) (string, error)
- func Ext(path string) string
- func FromSlash(path string) string
- func Glob(pattern string) (matches []string, err error)
- func HasPrefix(p, prefix string) bool deprecated
- func IsAbs(path string) bool
- func IsLocal(path string) bool
- func Join(elem ...string) string
- func Localize(path string) (string, error)
- func Match(pattern, name string) (matched bool, err error)
- func Rel(basePath, targPath string) (string, error)
- func Split(path string) (dir, file string)
- func SplitList(path string) []string
- func ToSlash(path string) string
- func VolumeName(path string) string
- func Walk(root string, fn WalkFunc) error
- func WalkDir(root string, fn fs.WalkDirFunc) error
- type WalkFunc

### Examples ¶

- Base
- Dir
- Ext
- IsAbs
- Join
- Match
- Rel
- Split
- SplitList
- Walk

### Constants ¶

```
const (
	Separator     = os.PathSeparator
	ListSeparator = os.PathListSeparator
)
```

### Variables ¶

```
var ErrBadPattern = errors.New("syntax error in pattern")
```

ErrBadPattern indicates a pattern was malformed. 

```
var SkipAll error = fs.SkipAll
```

SkipAll is used as a return value from WalkFunc to indicate that all remaining files and directories are to be skipped. It is not returned as an error by any function. 

```
var SkipDir error = fs.SkipDir
```

SkipDir is used as a return value from WalkFunc to indicate that the directory named in the call is to be skipped. It is not returned as an error by any function. 

### Functions ¶

#### func Abs ¶ 

```
func Abs(path string) (string, error)
```

Abs returns an absolute representation of path. If the path is not absolute it will be joined with the current working directory to turn it into an absolute path. The absolute path name for a given file is not guaranteed to be unique. Abs calls Clean on the result. 

#### func Base ¶ 

```
func Base(path string) string
```

Base returns the last element of path. Trailing path separators are removed before extracting the last element. If the path is empty, Base returns ".". If the path consists entirely of separators, Base returns a single separator. 

Example ¶

```
package main

import (
	"fmt"
	"path/filepath"
)

func main() {
	fmt.Println("On Unix:")
	fmt.Println(filepath.Base("/foo/bar/baz.js"))
	fmt.Println(filepath.Base("/foo/bar/baz"))
	fmt.Println(filepath.Base("/foo/bar/baz/"))
	fmt.Println(filepath.Base("dev.txt"))
	fmt.Println(filepath.Base("../todo.txt"))
	fmt.Println(filepath.Base(".."))
	fmt.Println(filepath.Base("."))
	fmt.Println(filepath.Base("/"))
	fmt.Println(filepath.Base(""))

}

```

```
Output:
On Unix:
baz.js
baz
baz
dev.txt
todo.txt
..
.
/
.

```

Share Format Run

#### func Clean ¶ 

```
func Clean(path string) string
```

Clean returns the shortest path name equivalent to path by purely lexical processing. It applies the following rules iteratively until no further processing can be done: 

1. Replace multiple Separator elements with a single one.
2. Eliminate each . path name element (the current directory).
3. Eliminate each inner .. path name element (the parent directory) along with the non-.. element that precedes it.
4. Eliminate .. elements that begin a rooted path: that is, replace "/.." by "/" at the beginning of a path, assuming Separator is '/'.

The returned path ends in a slash only if it represents a root directory, such as "/" on Unix or `C:\` on Windows. 

Finally, any occurrences of slash are replaced by Separator. 

If the result of this process is an empty string, Clean returns the string ".". 

On Windows, Clean does not modify the volume name other than to replace occurrences of "/" with `\`. For example, Clean("//host/share/../x") returns `\\host\share\x`. 

See also Rob Pike, “Lexical File Names in Plan 9 or Getting Dot-Dot Right,” https://9p.io/sys/doc/lexnames.html 

#### func Dir ¶ 

```
func Dir(path string) string
```

Dir returns all but the last element of path, typically the path's directory. After dropping the final element, Dir calls Clean on the path and trailing slashes are removed. If the path is empty, Dir returns ".". If the path consists entirely of separators, Dir returns a single separator. The returned path does not end in a separator unless it is the root directory. 

On Windows, given a volume-only name such as "C:", Dir returns "C:.", the current directory on drive C. To obtain the drive's root "C:\", use VolumeName combined with a separator. 

Example ¶

```
package main

import (
	"fmt"
	"path/filepath"
)

func main() {
	fmt.Println("On Unix:")
	fmt.Println(filepath.Dir("/foo/bar/baz.js"))
	fmt.Println(filepath.Dir("/foo/bar/baz"))
	fmt.Println(filepath.Dir("/foo/bar/baz/"))
	fmt.Println(filepath.Dir("/dirty//path///"))
	fmt.Println(filepath.Dir("dev.txt"))
	fmt.Println(filepath.Dir("../todo.txt"))
	fmt.Println(filepath.Dir(".."))
	fmt.Println(filepath.Dir("."))
	fmt.Println(filepath.Dir("/"))
	fmt.Println(filepath.Dir(""))

}

```

```
Output:
On Unix:
/foo/bar
/foo/bar
/foo/bar/baz
/dirty/path
.
..
.
.
/
.

```

Share Format Run

#### func EvalSymlinks ¶ 

```
func EvalSymlinks(path string) (string, error)
```

EvalSymlinks returns the path name after the evaluation of any symbolic links. If path is relative the result will be relative to the current directory, unless one of the components is an absolute symbolic link. EvalSymlinks calls Clean on the result. 

#### func Ext ¶ 

```
func Ext(path string) string
```

Ext returns the file name extension used by path. The extension is the suffix beginning at the final dot in the final element of path; it is empty if there is no dot. 

Example ¶

```
package main

import (
	"fmt"
	"path/filepath"
)

func main() {
	fmt.Printf("No dots: %q\n", filepath.Ext("index"))
	fmt.Printf("One dot: %q\n", filepath.Ext("index.js"))
	fmt.Printf("Two dots: %q\n", filepath.Ext("main.test.js"))
}

```

```
Output:
No dots: ""
One dot: ".js"
Two dots: ".js"

```

Share Format Run

#### func FromSlash ¶ 

```
func FromSlash(path string) string
```

FromSlash returns the result of replacing each slash ('/') character in path with a separator character. Multiple slashes are replaced by multiple separators. 

See also the Localize function, which converts a slash-separated path as used by the io/fs package to an operating system path. 

#### func Glob ¶ 

```
func Glob(pattern string) (matches []string, err error)
```

Glob returns the names of all files matching pattern or nil if there is no matching file. The syntax of patterns is the same as in Match. The pattern may describe hierarchical names such as /usr/*/bin/ed (assuming the Separator is '/'). 

Glob ignores file system errors such as I/O errors reading directories. The only possible returned error is ErrBadPattern, when pattern is malformed. 

 func HasPrefix deprecated 

```
func HasPrefix(p, prefix string) bool
```

HasPrefix exists for historical compatibility and should not be used. 

Deprecated: HasPrefix does not respect path boundaries and does not ignore case when required. 

#### func IsAbs ¶ 

```
func IsAbs(path string) bool
```

IsAbs reports whether the path is absolute. 

Example ¶

```
package main

import (
	"fmt"
	"path/filepath"
)

func main() {
	fmt.Println("On Unix:")
	fmt.Println(filepath.IsAbs("/home/gopher"))
	fmt.Println(filepath.IsAbs(".bashrc"))
	fmt.Println(filepath.IsAbs(".."))
	fmt.Println(filepath.IsAbs("."))
	fmt.Println(filepath.IsAbs("/"))
	fmt.Println(filepath.IsAbs(""))

}

```

```
Output:
On Unix:
true
false
false
false
true
false

```

Share Format Run

#### func IsLocal ¶ added in go1.20 

```
func IsLocal(path string) bool
```

IsLocal reports whether path, using lexical analysis only, has all of these properties: 

- is within the subtree rooted at the directory in which path is evaluated
- is not an absolute path
- is not empty
- on Windows, is not a reserved name such as "NUL"

If IsLocal(path) returns true, then Join(base, path) will always produce a path contained within base and Clean(path) will always produce an unrooted path with no ".." path elements. 

IsLocal is a purely lexical operation. In particular, it does not account for the effect of any symbolic links that may exist in the filesystem. 

#### func Join ¶ 

```
func Join(elem ...string) string
```

Join joins any number of path elements into a single path, separating them with an OS specific Separator. Empty elements are ignored. The result is Cleaned. However, if the argument list is empty or all its elements are empty, Join returns an empty string. On Windows, the result will only be a UNC path if the first non-empty element is a UNC path. 

Example ¶

```
package main

import (
	"fmt"
	"path/filepath"
)

func main() {
	fmt.Println("On Unix:")
	fmt.Println(filepath.Join("a", "b", "c"))
	fmt.Println(filepath.Join("a", "b/c"))
	fmt.Println(filepath.Join("a/b", "c"))
	fmt.Println(filepath.Join("a/b", "/c"))

	fmt.Println(filepath.Join("a/b", "../../../xyz"))

}

```

```
Output:
On Unix:
a/b/c
a/b/c
a/b/c
a/b/c
../xyz

```

Share Format Run

#### func Localize ¶ added in go1.23.0 

```
func Localize(path string) (string, error)
```

Localize converts a slash-separated path into an operating system path. The input path must be a valid path as reported by io/fs.ValidPath. 

[truncated at 420 lines: the page continues with API listings the rows do not cite]
