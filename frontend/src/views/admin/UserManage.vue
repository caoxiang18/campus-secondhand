<template>
  <div class="user-manage-page">
    <el-page-header content="用户管理" @back="$router.push('/admin')" />

    <el-card class="user-card">
      <template #header>
        <div class="card-header">
          <span>用户列表</span>
          <el-button type="primary" @click="fetchUsers">
            刷新
          </el-button>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="users"
        border
        style="width: 100%"
      >
        <el-table-column prop="id" label="用户ID" width="90" />

        <el-table-column prop="username" label="用户名" min-width="140" />

        <el-table-column label="角色" width="120">
          <template #default="{ row }">
            <el-tag :type="row.role === 'admin' ? 'warning' : 'success'">
              {{ row.role === 'admin' ? '管理员' : '普通用户' }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column label="状态" width="120">
          <template #default="{ row }">
            <el-tag :type="row.status === 'normal' ? 'success' : 'danger'">
              {{ row.status === 'normal' ? '正常' : '禁用' }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="phone" label="手机号" min-width="140">
          <template #default="{ row }">
            {{ row.phone || '-' }}
          </template>
        </el-table-column>

        <el-table-column prop="email" label="邮箱" min-width="190">
          <template #default="{ row }">
            {{ row.email || '-' }}
          </template>
        </el-table-column>

        <el-table-column label="注册时间" min-width="180">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="180" fixed="right">
          <template #default="{ row }">
            <el-button
              v-if="row.status === 'normal'"
              size="small"
              type="danger"
              plain
              :disabled="row.id === currentUserId"
              @click="handleDisable(row)"
            >
              禁用
            </el-button>

            <el-button
              v-if="row.status === 'disabled'"
              size="small"
              type="success"
              plain
              @click="handleEnable(row)"
            >
              启用
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty
        v-if="!loading && users.length === 0"
        description="暂无用户数据"
      />
    </el-card>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  disableUserApi,
  enableUserApi,
  getAllUsersApi
} from '../../api/user'
import { useUserStore } from '../../store/user'

const userStore = useUserStore()

const loading = ref(false)
const users = ref([])

const currentUserId = computed(() => userStore.user?.id)

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const fetchUsers = async () => {
  loading.value = true

  try {
    users.value = await getAllUsersApi()
  } finally {
    loading.value = false
  }
}

const handleDisable = async row => {
  if (row.id === currentUserId.value) {
    ElMessage.warning('不能禁用自己的账号')
    return
  }

  await ElMessageBox.confirm(
    `确定要禁用用户「${row.username}」吗？禁用后该用户将无法登录。`,
    '禁用用户',
    {
      type: 'warning'
    }
  )

  await disableUserApi(row.id)
  ElMessage.success('用户已禁用')
  fetchUsers()
}

const handleEnable = async row => {
  await ElMessageBox.confirm(
    `确定要启用用户「${row.username}」吗？`,
    '启用用户',
    {
      type: 'warning'
    }
  )

  await enableUserApi(row.id)
  ElMessage.success('用户已启用')
  fetchUsers()
}

onMounted(() => {
  fetchUsers()
})
</script>

<style scoped>
.user-manage-page {
  max-width: 1200px;
  margin: 0 auto;
  padding: 24px;
}

.user-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>