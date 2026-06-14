<template>
  <div class="profile-page">
    <el-page-header content="个人中心" @back="$router.push('/')" />

    <el-row :gutter="20" class="profile-content">
      <el-col :xs="24" :md="14">
        <el-card>
          <template #header>
            <div class="card-header">
              <span>个人资料</span>
              <el-button @click="fetchProfile">刷新</el-button>
            </div>
          </template>

          <el-form
            ref="profileFormRef"
            :model="profileForm"
            label-width="100px"
          >
            <el-form-item label="用户ID">
              <el-input v-model="profileForm.id" disabled />
            </el-form-item>

            <el-form-item label="用户名">
              <el-input v-model="profileForm.username" disabled />
            </el-form-item>

            <el-form-item label="角色">
              <el-tag :type="profileForm.role === 'admin' ? 'warning' : 'success'">
                {{ profileForm.role === 'admin' ? '管理员' : '普通用户' }}
              </el-tag>
            </el-form-item>

            <el-form-item label="账号状态">
              <el-tag :type="profileForm.status === 'normal' ? 'success' : 'danger'">
                {{ profileForm.status === 'normal' ? '正常' : '禁用' }}
              </el-tag>
            </el-form-item>

            <el-form-item label="手机号">
              <el-input
                v-model="profileForm.phone"
                placeholder="请输入手机号"
              />
            </el-form-item>

            <el-form-item label="邮箱">
              <el-input
                v-model="profileForm.email"
                placeholder="请输入邮箱"
              />
            </el-form-item>

            <el-form-item label="头像地址">
              <el-input
                v-model="profileForm.avatar"
                placeholder="请输入头像 URL 或上传图片后的地址"
              />
            </el-form-item>

            <el-form-item label="注册时间">
              <el-input :model-value="formatTime(profileForm.created_at)" disabled />
            </el-form-item>

            <el-form-item>
              <el-button type="primary" @click="handleUpdateProfile">
                保存资料
              </el-button>

              <el-button @click="$router.push('/')">
                返回首页
              </el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>

      <el-col :xs="24" :md="10">
        <el-card>
          <template #header>
            <span>修改密码</span>
          </template>

          <el-form
            ref="passwordFormRef"
            :model="passwordForm"
            :rules="passwordRules"
            label-width="100px"
          >
            <el-form-item label="原密码" prop="old_password">
              <el-input
                v-model="passwordForm.old_password"
                type="password"
                show-password
                placeholder="请输入原密码"
              />
            </el-form-item>

            <el-form-item label="新密码" prop="new_password">
              <el-input
                v-model="passwordForm.new_password"
                type="password"
                show-password
                placeholder="请输入新密码"
              />
            </el-form-item>

            <el-form-item label="确认密码" prop="confirm_password">
              <el-input
                v-model="passwordForm.confirm_password"
                type="password"
                show-password
                placeholder="请再次输入新密码"
              />
            </el-form-item>

            <el-form-item>
              <el-button type="danger" @click="handleUpdatePassword">
                修改密码
              </el-button>
            </el-form-item>
          </el-form>

          <el-alert
            title="密码修改成功后需要重新登录。"
            type="info"
            show-icon
            :closable="false"
          />
        </el-card>

        <el-card class="logout-card">
          <template #header>
            <span>账号操作</span>
          </template>

          <el-button type="danger" plain @click="handleLogout">
            退出登录
          </el-button>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'

import { useUserStore } from '../store/user'
import {
  getMyProfileApi,
  updateMyPasswordApi,
  updateMyProfileApi
} from '../api/user'

const router = useRouter()
const userStore = useUserStore()

const profileFormRef = ref(null)
const passwordFormRef = ref(null)

const profileForm = reactive({
  id: '',
  username: '',
  phone: '',
  email: '',
  avatar: '',
  role: '',
  status: '',
  created_at: ''
})

const passwordForm = reactive({
  old_password: '',
  new_password: '',
  confirm_password: ''
})

const passwordRules = {
  old_password: [
    { required: true, message: '请输入原密码', trigger: 'blur' },
    { min: 6, max: 50, message: '密码长度应在 6 到 50 个字符之间', trigger: 'blur' }
  ],
  new_password: [
    { required: true, message: '请输入新密码', trigger: 'blur' },
    { min: 6, max: 50, message: '密码长度应在 6 到 50 个字符之间', trigger: 'blur' }
  ],
  confirm_password: [
    { required: true, message: '请确认新密码', trigger: 'blur' },
    { min: 6, max: 50, message: '密码长度应在 6 到 50 个字符之间', trigger: 'blur' }
  ]
}

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const fetchProfile = async () => {
  const res = await getMyProfileApi()

  profileForm.id = res.id
  profileForm.username = res.username
  profileForm.phone = res.phone || ''
  profileForm.email = res.email || ''
  profileForm.avatar = res.avatar || ''
  profileForm.role = res.role
  profileForm.status = res.status
  profileForm.created_at = res.created_at

  userStore.user = res
  localStorage.setItem('user', JSON.stringify(res))
}

const handleUpdateProfile = async () => {
  const res = await updateMyProfileApi({
    phone: profileForm.phone || null,
    email: profileForm.email || null,
    avatar: profileForm.avatar || null
  })

  ElMessage.success('个人资料已更新')

  userStore.user = res
  localStorage.setItem('user', JSON.stringify(res))

  await fetchProfile()
}

const handleUpdatePassword = async () => {
  await passwordFormRef.value.validate()

  if (passwordForm.new_password !== passwordForm.confirm_password) {
    ElMessage.warning('两次新密码输入不一致')
    return
  }

  await ElMessageBox.confirm(
    '确认要修改密码吗？修改后需要重新登录。',
    '修改密码',
    {
      type: 'warning'
    }
  )

  await updateMyPasswordApi({
    old_password: passwordForm.old_password,
    new_password: passwordForm.new_password,
    confirm_password: passwordForm.confirm_password
  })

  ElMessage.success('密码修改成功，请重新登录')

  userStore.logout()
  router.push('/login')
}

const handleLogout = () => {
  userStore.logout()
  ElMessage.success('已退出登录')
  router.push('/login')
}

onMounted(() => {
  fetchProfile()
})
</script>

<style scoped>
.profile-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}

.profile-content {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logout-card {
  margin-top: 20px;
}
</style>