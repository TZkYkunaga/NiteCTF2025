
undefined1  [16] action(void)

{
  byte bVar1;
  void *__ptr;
  bool bVar2;
  undefined7 extraout_var;
  long in_FS_OFFSET;
  uint local_6c;
  char local_68 [72];
  long local_20;
  
  local_20 = *(long *)(in_FS_OFFSET + 0x28);
  puts("enter index:");
  scanf("%d",&local_6c);
  if (0xf < local_6c) {
    puts("wrong index");
    goto LAB_004015ca;
  }
  __ptr = *(void **)(list + (long)(int)local_6c * 8);
  printf("You chose %s \n",__ptr);
  bVar1 = *(byte *)((long)__ptr + 0x20);
  if (bVar1 != 2) {
    if (bVar1 < 3) {
      if (bVar1 == 0) {
        puts("You may leave a message about your encounter and leave..");
        read(0,local_68,0x30);
        bVar2 = count_char(local_68,0x25,0xd);
        if ((int)CONCAT71(extraout_var,bVar2) == 0) {
          puts("The message left for other adventurers..");
          printf(local_68);
        }
        else {
          puts("No one can handle that much knowledge..");
        }
        goto LAB_004015ca;
      }
    }
    else if (bVar1 != 3) goto LAB_004015ca;
  }
  puts("You have lost");
  *(undefined8 *)(list + (long)(int)local_6c * 8) = 0;
  free(__ptr);
LAB_004015ca:
  if (local_20 != *(long *)(in_FS_OFFSET + 0x28)) {
                    /* WARNING: Subroutine does not return */
    __stack_chk_fail();
  }
  return ZEXT816(0);
}


/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void main(void)

{
  long in_FS_OFFSET;
  int local_24;
  undefined8 local_20;
  
  local_20 = *(undefined8 *)(in_FS_OFFSET + 0x28);
  setbuf(_stdout,(char *)0x0);
  setbuf(_stdin,(char *)0x0);
  setbuf(_stderr,(char *)0x0);
  while( true ) {
    while( true ) {
      menu();
      scanf("%d",&local_24);
      if (local_24 != 2) break;
      action();
    }
    if (local_24 == 3) break;
    if (local_24 == 1) {
      make_char();
    }
    else {
      puts("wrong option");
    }
  }
                    /* WARNING: Subroutine does not return */
  exit(0);
}


undefined8 make_char(void)

{
  void *__buf;
  undefined8 extraout_RAX;
  ssize_t sVar1;
  long in_FS_OFFSET;
  uint local_14;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_14 = 0;
  puts("enter index:");
  scanf("%d",&local_14);
  if (local_14 < 0x10) {
    __buf = malloc(0x21);
    puts("Enter the class");
    printf("1.magician\n2.swordsman\n3.thief\n>>");
    scanf("%hhu",(long)__buf + 0x20);
    if (2 < (byte)(*(char *)((long)__buf + 0x20) - 1U)) {
      if (*(char *)((long)__buf + 0x20) == '\0') {
        puts("You aren\'t D3rdlord3");
        if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) goto LAB_00401430;
LAB_00401394:
        free(__buf);
        return extraout_RAX;
      }
      puts("Wrong class");
      if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) goto LAB_00401394;
      goto LAB_00401430;
    }
    printf("Enter the name for character\n>>");
    sVar1 = read(0,__buf,0x20);
    *(undefined1 *)((long)__buf + sVar1) = 0;
    *(void **)(list + (long)(int)local_14 * 8) = __buf;
  }
  else {
    puts("wrong index");
  }
  if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
    return 0;
  }
LAB_00401430:
                    /* WARNING: Subroutine does not return */
  __stack_chk_fail();
}


undefined8 make_char(void)

{
  void *__buf;
  undefined8 extraout_RAX;
  ssize_t sVar1;
  long in_FS_OFFSET;
  uint local_14;
  long local_10;
  
  local_10 = *(long *)(in_FS_OFFSET + 0x28);
  local_14 = 0;
  puts("enter index:");
  scanf("%d",&local_14);
  if (local_14 < 0x10) {
    __buf = malloc(0x21);
    puts("Enter the class");
    printf("1.magician\n2.swordsman\n3.thief\n>>");
    scanf("%hhu",(long)__buf + 0x20);
    if (2 < (byte)(*(char *)((long)__buf + 0x20) - 1U)) {
      if (*(char *)((long)__buf + 0x20) == '\0') {
        puts("You aren\'t D3rdlord3");
        if (local_10 != *(long *)(in_FS_OFFSET + 0x28)) goto LAB_00401430;
LAB_00401394:
        free(__buf);
        return extraout_RAX;
      }
      puts("Wrong class");
      if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) goto LAB_00401394;
      goto LAB_00401430;
    }
    printf("Enter the name for character\n>>");
    sVar1 = read(0,__buf,0x20);
    *(undefined1 *)((long)__buf + sVar1) = 0;
    *(void **)(list + (long)(int)local_14 * 8) = __buf;
  }
  else {
    puts("wrong index");
  }
  if (local_10 == *(long *)(in_FS_OFFSET + 0x28)) {
    return 0;
  }
LAB_00401430:
                    /* WARNING: Subroutine does not return */
  __stack_chk_fail();
}

