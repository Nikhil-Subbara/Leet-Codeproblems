/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* removeNthFromEnd(struct ListNode* head, int n) 
{
    struct ListNode* temp = head;
    int count = 0;
    while(temp->next!=NULL)
    {
        count++;
        temp=temp->next;
    }
    count++;
    struct ListNode* prev = head;
    int pos = count - (n-1);
    printf("%d %d",pos,count);
    temp=head;
    if(pos == 1)
    {
    temp = head;
    head = head->next;
    free(temp);
    return head;
    }
    for (int i = 1;i<=count;i++)
    {
        if(i==pos)
        {
            if (temp->next!=NULL)
            {
                prev->next=temp->next;
                temp->next = NULL;
                break;
            }
            else
            {
                prev->next = NULL;
                break;
            }
        }
        prev = temp;
        temp=temp->next;
    }
    return head;
}