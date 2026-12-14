struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) 
{
    struct ListNode* head1 = l1;
    struct ListNode* temp1 = head1;

    struct ListNode* head2 = l2;
    struct ListNode* temp2 = head2;

    struct ListNode* result = malloc(sizeof(struct ListNode));
    struct ListNode* res = result;

    int sum = 0;
    int carry = 0;

    while (temp1 != NULL || temp2 != NULL || carry != 0)
    {
        sum = carry;

        if (temp1 != NULL)
        {
            sum += temp1->val;
            temp1 = temp1->next;
        }

        if (temp2 != NULL)
        {
            sum += temp2->val;
            temp2 = temp2->next;
        }

        res->val = sum % 10;
        carry = sum / 10;

        if (temp1 != NULL || temp2 != NULL || carry != 0)
        {
            res->next = malloc(sizeof(struct ListNode));
            res = res->next;
        }
    }

    res->next = NULL;
    return result;
}