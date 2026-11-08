use std::collections::BinaryHeap;
use std::cmp::Reverse;

pub struct Solution;

impl Solution {
    pub fn assign_tasks(servers: Vec<i32>, tasks: Vec<i32>) -> Vec<i32> {
        let mut busy: BinaryHeap<Reverse<(i32, usize)>> = BinaryHeap::new();
        let mut free: BinaryHeap<Reverse<(i32, usize)>> = BinaryHeap::new();
        let mut ans = vec![0; tasks.len()];

        for (i, &w) in servers.iter().enumerate() {
            free.push(Reverse((w, i)));
        }

        let mut cur: i32 = 0;
        for (j, &n) in tasks.iter().enumerate() {
            cur = cur.max(j as i32);
            if free.is_empty() {
                cur = cur.max(busy.peek().unwrap().0 .0);
            }
            while let Some(&Reverse((t, idx))) = busy.peek() {
                if t <= cur {
                    free.push(Reverse((servers[idx], idx)));
                    busy.pop();
                } else {
                    break;
                }
            }
            let Reverse((_, idx)) = free.pop().unwrap();
            ans[j] = idx as i32;
            busy.push(Reverse((n + cur, idx)));
        }
        return ans;
    }
}