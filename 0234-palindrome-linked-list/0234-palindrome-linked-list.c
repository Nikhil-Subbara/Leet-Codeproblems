/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
bool isPalindrome(struct ListNode* head)
{
    int n = 0;
    struct ListNode* temp = head;
    while(temp->next!=NULL)
    {
        n++;
        temp = temp->next;
    }
    n++;
    int a [n];
    temp = head;
    int i = 0;
    while(temp->next!=NULL)
    {
        a[i]=temp->val;
        i++;
        temp = temp->next;
    }
    a[i]=temp->val;

    int j = n-1;
    i = 0;
    while(i<j)
    {
        if (a[i]==a[j])
        {
            i++;
            j--;
            //printf("%d %d",i,j);
        }
        else
        return false;
        printf("%d %d",i,j);
    }
    return true;
}