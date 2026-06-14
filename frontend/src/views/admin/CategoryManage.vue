<template>
  <div class="category-page">
    <el-page-header content="分类管理" @back="$router.push('/admin')" />

    <el-card class="category-card">
      <template #header>
        <div class="card-header">
          <span>商品分类列表</span>

          <div>
            <el-button type="primary" @click="openCreateDialog">
              新增分类
            </el-button>
            <el-button @click="fetchCategories">
              刷新
            </el-button>
          </div>
        </div>
      </template>

      <el-table
        v-loading="loading"
        :data="categories"
        border
        style="width: 100%"
      >
        <el-table-column prop="id" label="分类ID" width="100" />

        <el-table-column prop="name" label="分类名称" min-width="180" />

        <el-table-column label="分类描述" min-width="260">
          <template #default="{ row }">
            {{ row.description || '-' }}
          </template>
        </el-table-column>

        <el-table-column label="创建时间" min-width="180">
          <template #default="{ row }">
            {{ formatTime(row.created_at) }}
          </template>
        </el-table-column>

        <el-table-column label="操作" width="220" fixed="right">
          <template #default="{ row }">
            <el-button
              size="small"
              type="primary"
              plain
              @click="openEditDialog(row)"
            >
              编辑
            </el-button>

            <el-button
              size="small"
              type="danger"
              plain
              @click="handleDelete(row)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-empty
        v-if="!loading && categories.length === 0"
        description="暂无分类数据"
      />
    </el-card>

    <el-dialog
      v-model="dialogVisible"
      :title="dialogMode === 'create' ? '新增分类' : '编辑分类'"
      width="500px"
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="90px"
      >
        <el-form-item label="分类名称" prop="name">
          <el-input
            v-model="form.name"
            placeholder="请输入分类名称，例如：教材图书"
            maxlength="50"
            show-word-limit
          />
        </el-form-item>

        <el-form-item label="分类描述">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="4"
            placeholder="请输入分类描述"
            maxlength="255"
            show-word-limit
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <el-button @click="dialogVisible = false">
          取消
        </el-button>
        <el-button type="primary" @click="handleSubmit">
          保存
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { nextTick, onMounted, reactive, ref } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'

import {
  createCategoryApi,
  deleteCategoryApi,
  getCategoryListApi,
  updateCategoryApi
} from '../../api/category'

const loading = ref(false)
const categories = ref([])

const dialogVisible = ref(false)
const dialogMode = ref('create')
const formRef = ref(null)

const form = reactive({
  id: null,
  name: '',
  description: ''
})

const rules = {
  name: [
    { required: true, message: '请输入分类名称', trigger: 'blur' },
    { min: 1, max: 50, message: '分类名称长度应在 1 到 50 个字符之间', trigger: 'blur' }
  ]
}

const formatTime = time => {
  if (!time) return ''
  return new Date(time).toLocaleString()
}

const fetchCategories = async () => {
  loading.value = true

  try {
    categories.value = await getCategoryListApi()
  } finally {
    loading.value = false
  }
}

const resetForm = () => {
  form.id = null
  form.name = ''
  form.description = ''
  formRef.value?.clearValidate()
}

const openCreateDialog = async () => {
  dialogMode.value = 'create'
  dialogVisible.value = true

  await nextTick()
  resetForm()
}

const openEditDialog = async row => {
  dialogMode.value = 'edit'
  dialogVisible.value = true

  await nextTick()

  form.id = row.id
  form.name = row.name
  form.description = row.description || ''
  formRef.value?.clearValidate()
}

const handleSubmit = async () => {
  await formRef.value.validate()

  const data = {
    name: form.name,
    description: form.description || null
  }

  if (dialogMode.value === 'create') {
    await createCategoryApi(data)
    ElMessage.success('分类新增成功')
  } else {
    await updateCategoryApi(form.id, data)
    ElMessage.success('分类修改成功')
  }

  dialogVisible.value = false
  fetchCategories()
}

const handleDelete = async row => {
  await ElMessageBox.confirm(
    `确定要删除分类「${row.name}」吗？如果该分类下已有商品，可能会删除失败。`,
    '删除分类',
    {
      type: 'warning'
    }
  )

  await deleteCategoryApi(row.id)
  ElMessage.success('分类删除成功')
  fetchCategories()
}

onMounted(() => {
  fetchCategories()
})
</script>

<style scoped>
.category-page {
  max-width: 1100px;
  margin: 0 auto;
  padding: 24px;
}

.category-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>