includelib kernel32.lib

extrn WriteFile: proc
extrn GetStdHandle: proc

.data
    string byte "Hello, World!"
    flag byte 72h, 74h, 6bh, 7bh, 73h, 31h, 6dh, 70h, 6ch, 33h, 5fh, 34h, 73h, 73h, 33h, 6dh, 62h, 6ch, 79h, 5fh, 74h, 34h, 73h, 6bh, 21h, 7dh
.code
main proc
    sub rsp, 40
    mov rcx, -11
    call GetStdHandle
    mov rcx, rax
    lea rdx, string
    mov r8d, 13
    xor r9, r9
    mov qword ptr [rsp + 32], 0
    call WriteFile
    add rsp, 40
    ret
main endp
end